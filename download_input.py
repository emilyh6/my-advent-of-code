
import os
import argparse
from dotenv import load_dotenv
import requests
from pathlib import Path

load_dotenv()

def download_input(year, day, is_challenge):
    session = os.getenv("AOC_SESSION")

    if not session:
        raise ValueError("Missing AOC_SESSION environment variable")

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    response = requests.get(
        url,
        cookies={"session": session},
        headers={"User-Agent": "MyAoCPracticeScript"}
    )

    response.raise_for_status()

    if "Puzzle inputs differ by user" in response.text:
        raise ValueError("Authentication failed")

    # Save input in a year/day folder
    if is_challenge:
        folder = Path(str(year)) / f"Day{day:02}"
    else:
        folder = Path("Practices") / str(year) / f"Day{day:02}"

    folder.mkdir(parents=True, exist_ok=True)

    file_path = folder / f"{year}D{day}.txt"
    file_path.write_text(response.text)

    print(f"Input saved to {file_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Download Advent of Code puzzle input"
    )

    parser.add_argument("year", type=int, help="Advent of Code year")
    parser.add_argument("day", type=int, help="Puzzle day")
    parser.add_argument(
        "--practice",
        action="store_true",
        help="Save input under the Practices directory"
    )

    args = parser.parse_args()
    download_input(args.year, args.day, not args.practice)

