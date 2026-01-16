# GitAI

Intelligent PR and commit organization tool.

## Installation

```bash
pip install -e .
```

Or install dependencies manually:

```bash
pip install langchain-ollama
```

## Usage

### Split command

Split changes into Pull Requests:

```bash
gitai split --diff-file path/to/diff.patch --user-description "Description"
```

With debug logging:

```bash
gitai split -v --diff-file path/to/diff.patch --user-description "Description"
```

### Options

- `--diff-file`, `-f`: Path to diff file to analyze (required)
- `--user-description`, `-d`: User description for PRs (text or file path)
- `--model`, `-m`: Ollama model to use (default: llama3.2:3b)
- `-v`, `--verbose`: Enable debug logging

## Output

The command creates a `.gitai/` directory with subdirectories for each PR:

```
.gitai/
  pr_pr1/
    info.txt
  pr_pr2/
    info.txt
  ...
```

Each `info.txt` file contains:
- ID: PR identifier
- Name: PR name
- Description: Brief description

## Requirements

- Python 3.8+
- Ollama installed and running
- langchain-ollama package
