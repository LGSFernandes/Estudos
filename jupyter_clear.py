from pathlib import Path
import nbformat

for file in Path(".").rglob("*.ipynb"):
    notebook = nbformat.read(file, as_version=4)

    for cell in notebook.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None

    nbformat.write(notebook, file)
    print(f"Limpo: {file}")