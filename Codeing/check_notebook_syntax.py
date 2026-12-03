import json
import sys
from pathlib import Path


NOTEBOOKS = [
    "Codeing/AAM, EBCA, FM, KWConv 100.ipynb",
    "Codeing/AAM, EBCA, FM, KWConv 100 - Results and Status.ipynb",
]


def check_notebook(path):
    errors = []

    try:
        with path.open(encoding="utf-8") as file:
            notebook = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: {path}: {error}")
        return 1

    for index, cell in enumerate(notebook.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue

        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(source)

        if not source.strip():
            continue

        try:
            compile(source, f"{path} (cell {index})", "exec")
        except SyntaxError as error:
            errors.append(
                f"{path}: cell {index}, "
                f"line {error.lineno}: {error.msg}"
            )

    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        return 1

    print(f"PASS: {path}")
    return 0


def main():
    failed = False

    notebooks = [Path(arg) for arg in sys.argv[1:]] or [
        Path(notebook) for notebook in NOTEBOOKS
    ]

    for notebook in notebooks:
        if check_notebook(notebook):
            failed = True

    if failed:
        sys.exit(1)

    print("All notebook syntax checks passed.")


if __name__ == "__main__":
    main()
