# scriptgen

`scriptgen` is a small command-line tool that turns a short prompt into a structured video, podcast, or ad script. Version 1 uses deterministic templates and does not connect to an AI service.

## Requirements

- Python 3.11 or newer
- pip

## Install

From the repository root, install the package in editable mode:

```bash
python -m pip install -e .
```

This installs the `scriptgen` command in the active Python environment. No external runtime dependencies are required.

## Usage

```bash
scriptgen generate --prompt "How to build a morning routine" --type video
scriptgen generate --prompt "How to build a morning routine" --type podcast
scriptgen generate --prompt "How to build a morning routine" --type ad
```

Each generated script contains a title, hook, three numbered body sections, and a closing call to action. Supported types are `video`, `podcast`, and `ad`. A prompt is required and cannot be blank.

Example output:

```text
Title: How to build a morning routine: A Quick Video Guide
Hook: Want to know how to approach how to build a morning routine? Start here.
Body:
1. Set a clear goal for how to build a morning routine and keep the first step manageable.
2. Choose one practical action and make time to try it today.
3. Notice what works, adjust your approach, and build on your progress.
CTA: Try the first step today, and share what works for you.
```

Invalid types, missing prompts, and blank prompts display an error and exit with a non-zero status.

## Tests

Run the standard-library `unittest` suite from the repository root:

```bash
python -m unittest discover -s tests -v
```
