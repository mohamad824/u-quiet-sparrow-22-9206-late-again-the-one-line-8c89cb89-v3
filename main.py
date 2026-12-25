EXCUSE = "My calendar invite said 9:00 AM 'my timezone' — actually Tokyo time, so I marched into a 7 AM meeting arguing with itself over who was late."

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
