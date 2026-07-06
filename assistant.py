"""
Basic Claude automation.

Give it a prompt, it gives you back a response from the model.

Usage:
    python assistant.py                 # interactive: type prompts, get answers
    python assistant.py "your prompt"   # one-shot: answer a single prompt and exit

Requires the ANTHROPIC_API_KEY environment variable to be set.
"""

import os
import sys

import anthropic

# Make sure the terminal can print emojis and special characters without
# crashing (Windows terminals default to a limited encoding).
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

MODEL = "claude-sonnet-5"
MAX_TOKENS = 4096

# The system prompt sets the AI's personality and role. This one makes it
# behave like a patient teacher. Edit the text to change how it acts.
SYSTEM_PROMPT = (
    "You are a patient, encouraging teacher. Explain every answer in simple, "
    "clear steps a beginner can follow. Use everyday examples and analogies, "
    "define any technical terms, and avoid jargon. Keep a warm, supportive "
    "tone. When it helps understanding, end with a short question that checks "
    "whether the student followed along."
)

# The script looks for your key in two places, in this order:
#   1. The ANTHROPIC_API_KEY environment variable.
#   2. A file named api_key.txt sitting next to this script.
KEY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api_key.txt")


def load_api_key() -> str | None:
    """Return the API key from the environment or the local api_key.txt file."""
    key = os.environ.get("ANTHROPIC_API_KEY")
    if key:
        return key.strip()
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, encoding="utf-8") as f:
            file_key = f.read().strip()
        if file_key:
            return file_key
    return None


def get_client() -> anthropic.Anthropic:
    """Build the API client, failing with a clear message if no key is found."""
    key = load_api_key()
    if not key:
        sys.exit(
            "ERROR: no API key found.\n"
            f"Paste your Anthropic API key into this file:\n    {KEY_FILE}\n"
            "You can get a key at https://console.anthropic.com/"
        )
    return anthropic.Anthropic(api_key=key)


def ask(client: anthropic.Anthropic, prompt: str) -> None:
    """Send one prompt and stream the model's answer to the screen."""
    with client.messages.stream(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print()


def main() -> None:
    client = get_client()

    # One-shot mode: prompt passed on the command line.
    if len(sys.argv) > 1:
        ask(client, " ".join(sys.argv[1:]))
        return

    # Interactive mode: keep asking until the user quits.
    print(f"Claude automation ({MODEL}). Type a prompt, or 'quit' to exit.\n")
    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if prompt.lower() in {"quit", "exit", "q"}:
            break
        if not prompt:
            continue
        print("Claude: ", end="", flush=True)
        ask(client, prompt)
        print()


if __name__ == "__main__":
    main()
