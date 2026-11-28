"""AI Writing Assistant - a small CLI app using OpenAI or Gemini.

Run:  python app.py
"""

import json
import re
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from prompts import FORMATS, TEMPERATURE_PRESETS, TEMPLATES
from providers import DEFAULT_MODELS, available_providers, generate

load_dotenv()

OUTPUT_DIR = Path("outputs")


# ---------- input helpers ----------

def choose(prompt: str, options: list[str], default: str | None = None) -> str:
    """Ask the user to pick one of `options` by number or name."""
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        raw = input(f"{prompt} [{default or options[0]}]: ").strip().lower()
        if not raw:
            return default or options[0]
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1]
        if raw in options:
            return raw
        print("  Invalid choice, try again.")


def ask_temperature(default: float) -> float:
    print(f"\nTemperature (0 = focused, 2 = very random). Presets: "
          + ", ".join(f"{k}={v}" for k, v in TEMPERATURE_PRESETS.items()))
    while True:
        raw = input(f"Preset name or number [{default}]: ").strip().lower()
        if not raw:
            return default
        if raw in TEMPERATURE_PRESETS:
            return TEMPERATURE_PRESETS[raw]
        try:
            value = float(raw)
            if 0.0 <= value <= 2.0:
                return value
        except ValueError:
            pass
        print("  Enter a preset name or a number between 0 and 2.")


def read_multiline(label: str) -> str:
    print(f"{label} (type END on its own line to finish):")
    lines = []
    while (line := input()) .strip() != "END":
        lines.append(line)
    return "\n".join(lines)


def collect_fields(template: dict) -> dict:
    values = {}
    for key, (label, default) in template["fields"].items():
        if key == "code":
            values[key] = read_multiline(label)
            continue
        suffix = f" [{default}]" if default else ""
        while True:
            raw = input(f"{label}{suffix}: ").strip()
            if raw:
                values[key] = raw
                break
            if default is not None:
                values[key] = default
                break
            print("  This field is required.")
    return values


# ---------- output helpers ----------

def format_output(text: str, fmt: str) -> str:
    """Post-process the model output based on the chosen format."""
    if fmt == "json":
        cleaned = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
        try:
            return json.dumps(json.loads(cleaned), indent=2, ensure_ascii=False)
        except json.JSONDecodeError:
            return "(Model did not return valid JSON, showing raw output)\n" + text
    if fmt == "plain":
        return re.sub(r"[#*`_]{1,3}", "", text)
    return text


def save_output(text: str, template_name: str, fmt: str) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    ext = {"markdown": "md", "plain": "txt", "json": "json"}[fmt]
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = OUTPUT_DIR / f"{template_name}_{stamp}.{ext}"
    path.write_text(text, encoding="utf-8")
    return path


# ---------- main loop ----------

def main() -> None:
    providers = available_providers()
    if not providers:
        print("No API key found. Copy .env.example to .env and add a key.")
        return

    print("=== AI Writing Assistant ===")
    print("\nProvider:")
    provider = choose("Choose provider", providers)
    print(f"Using {provider} ({DEFAULT_MODELS[provider]})")

    while True:
        print("\nWhat do you want to write?")
        names = list(TEMPLATES) + ["quit"]
        choice = choose("Template", names)
        if choice == "quit":
            print("Goodbye!")
            break

        template = TEMPLATES[choice]
        print(f"\n--- {template['label']} ---")
        values = collect_fields(template)

        temperature = ask_temperature(template["default_temp"])
        print("\nOutput format:")
        fmt = choose("Format", list(FORMATS), "markdown")

        system = f"{template['system']}\n\n{FORMATS[fmt]}"
        user = template["user"].format(**values)

        print("\nGenerating...\n")
        try:
            raw = generate(provider, system, user, temperature)
        except Exception as exc:  # network, auth, quota, etc.
            print(f"Error from {provider}: {exc}")
            continue

        result = format_output(raw, fmt)
        print("=" * 60)
        print(result)
        print("=" * 60)

        if input("\nSave to file? (y/n) [n]: ").strip().lower() == "y":
            print(f"Saved to {save_output(result, choice, fmt)}")


if __name__ == "__main__":
    main()
