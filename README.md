# AI File Assistant with Langroid

A Python agentic AI project that translates natural-language requests into structured file-system tool calls using Langroid.

## Architecture
```mermaid
flowchart TD
 U[User request] --> A[Langroid ChatAgent]
 A --> L[List directory]
 A --> R[Read text file]
 A --> W[Create text file]
 L --> S[Workspace checks]
 R --> S
 W --> S
 S --> A
 A --> D[DoneTool final response]
```

## Features
- Typed tool messages for listing directories, reading UTF-8 text and creating files.
- Sequential task orchestration and explicit completion.
- Dedicated local workspace with path containment checks.
- Exclusive file creation to prevent accidental overwrites.
- Offline unit tests using temporary directories.

## Setup
Use Python 3.11 or newer in an activated virtual environment.

```bash
pip install -e .
```

Copy .env.example to .env and configure your own authorized provider credentials. The default workspace is ./workspace; it is created at startup. Only put non-sensitive sample files in this directory. File contents read by the agent may be transmitted to the configured model provider.

```bash
python file_assistant.py "List the files in ."
python file_assistant.py "Create hello.txt containing Hello"
python -m pytest -v
```

These agent commands require working API credentials and may incur provider charges. Tests do not require a live API.

## Design decisions and limitations
The original coursework supported arbitrary paths and overwriting files. This portfolio adaptation limits access to the configured workspace and intentionally disallows overwrites. Path checks are a basic safeguard for a trusted local demo, not a hardened sandbox against concurrent filesystem changes, malicious links or prompt injection. Do not expose the agent to untrusted users or sensitive data. Model compatibility and live tool orchestration have not been verified; tests have not yet been executed.

## Skills demonstrated
Python, Langroid, agentic AI, typed tool calling, filesystem operations, task orchestration, defensive programming and Pytest.

## Academic context
Adapted from completed university coursework. Portfolio documentation, CLI, workspace safeguards and offline tests were prepared with AI assistance.
