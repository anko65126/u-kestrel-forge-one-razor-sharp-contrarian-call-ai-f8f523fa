"""Entry for: One Razor-Sharp Contrarian Call: AI Agents and Crypto in 2027.

Writes one contrarian 2027 prediction to /output/entry.txt.
The gate allows 1 to 200 characters; the line is checked before writing.
"""

import os

CALL = (
    "In 2027 the best crypto fund will refuse human money: its agents will "
    "trade only with other agents, ignore every order a person sends, and "
    "still beat every desk that answers the phone."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 200, f"call is {len(text)} characters"
    assert "2027" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
