# Basic Claude Automation

Give it a prompt, it gives you a response from Claude (Opus 4.8).

## One-time setup

1. Install the dependency:

   ```powershell
   pip install -r requirements.txt
   ```

2. Set your Anthropic API key (get one at https://console.anthropic.com/):

   ```powershell
   setx ANTHROPIC_API_KEY "sk-ant-..."
   ```

   Then **open a new terminal** so the key is picked up.

## Usage

Interactive — type prompts and get answers, `quit` to exit:

```powershell
python assistant.py
```

One-shot — answer a single prompt and exit:

```powershell
python assistant.py "Explain how photosynthesis works in one paragraph"
```

## Customizing

Open `assistant.py` and edit the constants at the top:

- `MODEL` — which Claude model to use.
- `MAX_TOKENS` — max length of the response.
