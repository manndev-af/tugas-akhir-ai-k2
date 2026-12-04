"""Owner: Annisa; reuse shared feature validator, never silently drop invalid rows."""


def validate_dataset(frame):
    """TODO DE-02: schema, missing/duplicate IDs, labels, bounds, L/P audit groups.

    Acceptance: actionable error with row/column, 800 synthetic records, zero raw identifiers.
    """
    raise NotImplementedError("DE-02 / Annisa: validasi dataset offline.")


"""Owner: Annisa. Formula reference: docs/references/group-guide.txt, pages 5–6."""


ROWS = 800


DATA_SEED = 2


def generate_dataset(output="data/datasets/raw/kuesioner_stres.csv"):
    """TODO DE-01: preserve lecturer RNG draw order and formula, use independent UUID IDs.

    Acceptance: 800 rows, seed=2 numeric reproducibility, no identifying columns,
    eight features + id_responden/jenis_kelamin/risiko_stres; validate before writing.
    UUID randomness must not consume the NumPy generator's state.
    """
    raise NotImplementedError(
        "DE-01 / Annisa: implementasi generator sesuai PDF, bukan data klinis."
    )


if __name__ == "__main__":
    generate_dataset()
