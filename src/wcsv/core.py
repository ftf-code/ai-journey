from pathlib import Path
def count_lines(path: Path) -> int:
    """返回该文件的行数。空文件返回 0。"""
    with path.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)
    

def scan_python_files(root: Path):
    skip_dirs = {".venv", "venv", "__pycache__"}
    if not root.is_dir():
        return []
    py_files = [
        p for p in root.rglob("*.py")
        if not any(part in skip_dirs for part in p.parts)
    ]
    return sorted(py_files)


    