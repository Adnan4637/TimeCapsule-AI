"""Check notebook structure, current Python cells and local documentation links."""
import ast
import re
from pathlib import Path

import nbformat

root = Path(__file__).resolve().parent
current = root / "notebooks/TimeCapsule_AI_FLUX.ipynb"
archive = root / "notebooks/archive/TimeCapsule_Original.ipynb"
for path in (current, archive):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    if path == current:  # The archive contains Colab shell commands and magics.
        for index, cell in enumerate(notebook.cells, 1):
            if cell.cell_type == "code":
                ast.parse(cell.source, filename=f"{path.name} cell {index}")
    print(f"Validated {path.name} ({len(notebook.cells)} cells)")

for path in [root / "README.md", *root.glob("docs/*.md"), root / "THIRD_PARTY_NOTICES.md"]:
    for link in re.findall(r'(?:\]\(|src="|href=")([^)"\s]+)', path.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://", "#")):
            continue
        if not (path.parent / link.split("#")[0]).is_file():
            raise FileNotFoundError(f"{path.name} links to missing file {link}")
print("Local documentation links passed")
