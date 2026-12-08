"""Hundred-play pitch jam: writes the four-line pitch to /output/entry.txt."""
import os

ENTRY = (
    "Tidepost: you are the last mail carrier in a city that sinks and "
    "resurfaces on a twelve-minute tide.\n"
    "Hook: every street you memorized is underwater by the time you return, "
    "so the map is a rumor and the rooftops are the road.\n"
    "Loop: grab three letters, read the tide gauge, sprint, swim and "
    "rooftop-hop to deliver before the ink runs, then spend stamps on "
    "better boots, a grapple umbrella and waterproof satchels.\n"
    "Replay: tide height, current direction and which districts surface "
    "change every run, residents remember late deliveries, and a daily "
    "seed turns one perfect route into a leaderboard chase against yesterday's you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
