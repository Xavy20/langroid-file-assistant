"""Typed file tools for a dedicated local demo workspace."""
import os
from pathlib import Path
import langroid as lr
from langroid.pydantic_v1 import Field


def workspace_path(path: str) -> Path:
    root = Path(os.getenv("FILE_ASSISTANT_WORKSPACE", "workspace")).resolve()
    root.mkdir(parents=True, exist_ok=True)
    target = (root / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path must remain inside the workspace.")
    return target


class ListDirTool(lr.ToolMessage):
    request: str = "list_dir"
    purpose: str = "List files and directories within the workspace."
    path: str = Field(..., description="Workspace-relative directory path.")

    def handle(self) -> str:
        try:
            return "\n".join(sorted(p.name for p in workspace_path(self.path).iterdir()))
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"


class ReadFileTool(lr.ToolMessage):
    request: str = "read_file"
    purpose: str = "Read a UTF-8 text file within the workspace."
    path: str = Field(..., description="Workspace-relative file path.")

    def handle(self) -> str:
        try:
            return workspace_path(self.path).read_text(encoding="utf-8")
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"


class WriteFileTool(lr.ToolMessage):
    request: str = "write_file"
    purpose: str = "Create a new text file without overwriting existing files."
    path: str = Field(..., description="Workspace-relative new file path.")
    content: str = Field(..., description="Text to write.")

    def handle(self) -> str:
        try:
            with workspace_path(self.path).open("x", encoding="utf-8") as file:
                file.write(self.content)
            return f"Successfully wrote to '{self.path}'."
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
