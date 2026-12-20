import os

LINES = [
    "Snooze Alibi writes the perfect late-to-work excuse before your boss finishes typing \u201c??\u201d.",
    "Choose a tone -- sheepish, heroic, or legally distinct from lying -- and send: \u201cMy cat sat on my alarm, so legally she was my manager this morning.\u201d",
    "\u2022 400+ excuses: traffic, weather, pets, mysterious plumbing",
    "\u2022 Believability meter flags lines that won't survive \u201cwhich train?\u201d",
    "\u2022 Remembers who heard what, so no goldfish twice for your boss",
    "Download Snooze Alibi and be late like you meant it.",
]


def main():
    text = "\n".join(LINES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
