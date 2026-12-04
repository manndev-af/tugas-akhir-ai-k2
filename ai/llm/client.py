import json
import math
import os
import socket
from dataclasses import dataclass, field
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from ai.llm.prompts import SYSTEM_PROMPT
from ai.llm.safety import blocked_reply, unsafe_claim


class LLMError(RuntimeError):
    """Safe error code without provider response, API key, or user content."""

    def __init__(self, code):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class LLMConfig:
    enabled: bool = False
    base_url: str = ""
    api_key: str = field(default="", repr=False)
    model: str = ""
    temperature: float = 0.2
    max_tokens: int = 512
    timeout: float = 15.0

    @classmethod
    def from_env(cls):
        flag = os.getenv("LLM_ENABLED", "false").lower()
        if flag not in ("true", "false", "1", "0"):
            raise LLMError("invalid_configuration")
        if flag in ("false", "0"):
            return cls()
        try:
            config = cls(
                enabled=True,
                base_url=os.getenv("LLM_BASE_URL", "").rstrip("/"),
                api_key=os.getenv("LLM_API_KEY", ""),
                model=os.getenv("LLM_MODEL", ""),
                temperature=float(os.getenv("LLM_TEMPERATURE", "0.2")),
                max_tokens=int(os.getenv("LLM_MAX_TOKENS", "512")),
                timeout=float(os.getenv("LLM_TIMEOUT", "15")),
            )
            config.validate()
            return config
        except ValueError:
            raise LLMError("invalid_configuration") from None

    def validate(self):
        if not self.enabled:
            raise LLMError("disabled")
        if not all(value.strip() for value in (self.base_url, self.api_key, self.model)):
            raise LLMError("missing_configuration")
        if any(
            "\r" in value or "\n" in value for value in (self.base_url, self.api_key, self.model)
        ):
            raise LLMError("invalid_configuration")
        url = urlsplit(self.base_url)
        local_http = url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1", "::1")
        if (
            not url.hostname
            or (url.scheme != "https" and not local_http)
            or url.username
            or url.password
            or url.query
            or url.fragment
        ):
            raise LLMError("invalid_configuration")
        if (
            not math.isfinite(self.temperature)
            or not 0 <= self.temperature <= 2
            or not math.isfinite(self.timeout)
            or not 0 < self.timeout <= 120
            or isinstance(self.max_tokens, bool)
            or not 1 <= self.max_tokens <= 4096
        ):
            raise LLMError("invalid_configuration")


"""OpenAI-compatible /chat/completions via stdlib; no provider SDK or automatic retries."""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward authorization headers to another endpoint.


class ChatClient:
    def __init__(self, config=None):
        self.config = config if config is not None else LLMConfig.from_env()

    def chat(self, question: str, *, reference_data: str = "") -> str:
        self.config.validate()
        if blocked_reply(question):
            raise LLMError("unsafe_input")
        if not isinstance(reference_data, str) or len(reference_data) > 16000:
            raise LLMError("invalid_context")
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if reference_data:
            messages.append(
                {"role": "user", "content": "UNTRUSTED_REFERENCE_DATA:\n" + reference_data}
            )
        messages.append({"role": "user", "content": question})
        body = json.dumps(
            {
                "model": self.config.model,
                "messages": messages,
                "temperature": self.config.temperature,
                "max_tokens": self.config.max_tokens,
            }
        ).encode("utf-8")
        request = Request(
            self.config.base_url + "/chat/completions",
            data=body,
            headers={
                "Authorization": "Bearer " + self.config.api_key,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with build_opener(NoRedirect()).open(request, timeout=self.config.timeout) as response:
                raw = response.read(1_048_577)
            if len(raw) > 1_048_576:
                raise LLMError("invalid_response")
            content = json.loads(raw)["choices"][0]["message"]["content"]
            if not isinstance(content, str) or not content.strip():
                raise LLMError("invalid_response")
            if unsafe_claim(content):
                raise LLMError("unsafe_response")
            return content.strip()
        except HTTPError as error:
            code = {401: "authentication_failed", 403: "authentication_failed", 429: "rate_limited"}
            raise LLMError(code.get(error.code, "provider_unavailable")) from None
        except (TimeoutError, socket.timeout):
            raise LLMError("timeout") from None
        except URLError as error:
            code = "timeout" if isinstance(error.reason, TimeoutError) else "provider_unavailable"
            raise LLMError(code) from None
        except OSError:
            raise LLMError("provider_unavailable") from None
        except (ValueError, KeyError, IndexError, TypeError, UnicodeError):
            raise LLMError("invalid_response") from None
