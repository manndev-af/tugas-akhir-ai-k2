"use strict";

const form = document.querySelector("#screening-form");
if (form) {
  const steps = [...form.querySelectorAll("[data-step]")];
  const previous = document.querySelector("#previous");
  const next = document.querySelector("#next");
  let current = 0;
  function showStep() {
    steps.forEach((step, index) => { step.hidden = index !== current; });
    previous.hidden = current === 0;
    next.hidden = current === steps.length - 1;
    document.querySelector("#submit").hidden = current !== steps.length - 1;
    document.querySelector("#progress").value = current + 1;
    document.querySelector("#step-label").textContent = `Bagian ${current + 1} dari 3`;
    const review = document.querySelector("#review");
    review.replaceChildren();
    for (const input of form.querySelectorAll('input[type="number"]')) {
      const term = document.createElement("dt");
      term.textContent = input.closest("label").firstChild.textContent.trim();
      const value = document.createElement("dd");
      value.textContent = input.value || "Belum diisi";
      review.append(term, value);
    }
  }
  next.addEventListener("click", () => {
    const inputs = [...steps[current].querySelectorAll("input"), form.elements.consent];
    if (inputs.every(input => input.reportValidity())) {
      current += 1;
      showStep();
      steps[current].querySelector("input").focus();
    }
  });
  previous.addEventListener("click", () => { current -= 1; showStep(); });
  // Reveal invalid fields before native validation tries to focus a hidden input.
  form.addEventListener("invalid", event => {
    const index = steps.findIndex(step => step.contains(event.target));
    if (index >= 0) { current = index; showStep(); }
  }, true);
  showStep();
}
