from pathlib import Path

from wcsv.core import count_lines, scan_python_files


def test_count_lines_empty(tmp_path: Path) -> None:
    """空文件应该返回 0。"""
    f = tmp_path / "empty.py"
    f.write_text("", encoding="utf-8")
    assert count_lines(f) == 0

def test_count_lines_multi_no_trailing_newline(tmp_path: Path) -> None:
    """1. 多行文件，内容 a\nb\nc，末尾无换行，行数应为 3"""
    f = tmp_path / "test.py"
    f.write_text("a\nb\nc", encoding="utf-8")
    assert count_lines(f) == 3


def test_scan_python_files_skip_venv(tmp_path: Path) -> None:
    """2. 正常目录：a.py、b.py、c.txt、.venv/d.py，只拿到 a.py, b.py"""
    (tmp_path / "a.py").write_text("x")
    (tmp_path / "b.py").write_text("x")
    (tmp_path / "c.txt").write_text("x")
    venv_dir = tmp_path / ".venv"
    venv_dir.mkdir()
    (venv_dir / "d.py").write_text("x")

    result = scan_python_files(tmp_path)
    names = sorted(p.name for p in result)
    assert names == ["a.py", "b.py"]


def test_scan_python_files_empty_dir(tmp_path: Path) -> None:
    """3. 空目录返回空列表"""
    result = scan_python_files(tmp_path)
    assert result == []


def test_scan_python_files_non_exist_dir(tmp_path: Path):
    """4. 不存在的目录返回空列表，不抛异常"""
    missing = tmp_path / "not_exist"
    result = scan_python_files(missing)
    assert result == []
