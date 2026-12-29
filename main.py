"""CLI entry point for the AI Productivity Toolkit."""
import argparse
import json
from prompts import TASKS
from toolkit import run_task
from model import LocalModel

def main():
    parser = argparse.ArgumentParser(description="AI Productivity Toolkit")
    parser.add_argument("task", choices=TASKS, help="Workflow to run")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--text", help="Input text")
    group.add_argument("--file", help="Read input from a UTF-8 text file")
    args = parser.parse_args()
    try:
        if args.file:
            with open(args.file, encoding="utf-8") as f:
                text = f.read()
        elif args.text is not None:
            text = args.text
        else:
            text = input("Enter your text: ")
        if not text.strip():
            raise ValueError("Input cannot be blank.")
        print("Loading model (first run downloads weights)...")
        generator = LocalModel()
        result = run_task(args.task, text, generator.generate)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if result.get("status") == "validation_failed":
            print("The model could not return a valid label. Review the raw output.")
            return 2
        print("\nReview the AI output before using it.")
        return 0
    except (ValueError, OSError, RuntimeError, ImportError) as exc:
        print("Unable to complete task:", exc)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
