"""The Christmas Tree's Complaint on Christmas Morning."""

from pathlib import Path


def main():
    complaint = ", ".join((
        "I've held a crooked star, 200 lights and a cat since December 1st",
        "my water bowl is dry",
        "and now you're photographing the presents like they did the work.",
    ))
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((complaint + "\n").encode("utf-8"))
    print(complaint)


if __name__ == "__main__":
    main()
