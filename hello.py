#!/usr/bin/env python3
import sys
from datetime import datetime

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python3 {sys.argv[0]} <name>")
        sys.exit(1)

    name = sys.argv[1]
    # Get timezone-aware local current date and time
    now = datetime.now().astimezone()
    formatted_time = now.strftime("%a %b %d %H:%M:%S %Z %Y")

    print(f"Hello {name}, right now the time is {formatted_time}")

if __name__ == "__main__":
    main()
