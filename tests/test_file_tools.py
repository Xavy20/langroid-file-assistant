import pytest
from file_tools import ListDirTool, ReadFileTool, WriteFileTool


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    root = tmp_path / "workspace"
    root.mkdir()
    monkeypatch.setenv("FILE_ASSISTANT_WORKSPACE", str(root))
    return root


def test_list_sorted(workspace):
    (workspace / "b.txt").touch()
    (workspace / "a.txt").touch()
    assert ListDirTool(path=".").handle() == "a.txt\nb.txt"


def test_write_read(workspace):
    assert WriteFileTool(path="hello.txt", content="Hello").handle().startswith("Successfully")
    assert ReadFileTool(path="hello.txt").handle() == "Hello"


def test_no_overwrite(workspace):
    target = workspace / "hello.txt"
    target.write_text("Original")
    assert WriteFileTool(path="hello.txt", content="New").handle().startswith("Error:")
    assert target.read_text() == "Original"


def test_missing_file(workspace):
    assert ReadFileTool(path="missing.txt").handle().startswith("Error:")


def test_outside_workspace(workspace):
    outside = workspace.parent / "outside.txt"
    outside.write_text("Sample")
    assert ReadFileTool(path="../outside.txt").handle().startswith("Error:")
    assert WriteFileTool(path="../new.txt", content="Sample").handle().startswith("Error:")
    assert ListDirTool(path="..").handle().startswith("Error:")
    assert not (workspace.parent / "new.txt").exists()
