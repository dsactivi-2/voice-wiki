from pathlib import Path

from tools import check


def test_snapshot_and_instructions_ok() -> None:
    # On a healthy checkout both the data checks and the instruction check pass.
    assert check.main() == 0


def test_is_script_detects_main_guard(tmp_path: Path) -> None:
    script = tmp_path / "s.py"
    script.write_text('if __name__ == "__main__":\n    pass\n', encoding="utf-8")
    helper = tmp_path / "h.py"
    helper.write_text("def f():\n    return 1\n", encoding="utf-8")
    assert check._is_script(script) is True
    assert check._is_script(helper) is False


def test_instruction_files_in_sync() -> None:
    assert check.check_instructions() == []
