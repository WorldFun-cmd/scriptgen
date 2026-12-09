"""Command-line interface for scriptgen."""

import argparse

from .generator import SCRIPT_TYPES, Script, generate_script


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        prog="scriptgen",
        description="Generate a structured script from a short prompt.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    generate = commands.add_parser("generate", help="generate a script")
    generate.add_argument("--prompt", required=True, help="topic or idea for the script")
    generate.add_argument(
        "--type",
        required=True,
        choices=SCRIPT_TYPES,
        help="script format",
    )
    return parser


def format_script(script: Script) -> str:
    """Format a script for readable terminal output."""
    body = "\n".join(f"{index}. {section}" for index, section in enumerate(script.body, 1))
    return (
        f"Title: {script.title}\n"
        f"Hook: {script.hook}\n"
        f"Body:\n{body}\n"
        f"CTA: {script.cta}"
    )


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return its process status."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "generate":
        try:
            script = generate_script(args.prompt, args.type)
        except ValueError as error:
            parser.error(str(error))
        print(format_script(script))
        return 0

    return 0
