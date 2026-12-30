import argparse
import re


def milliseconds(text):
    match = re.fullmatch(r"([0-9]{2,6}):([0-9]{2}):([0-9]{2})\.([0-9]{3})", text)
    if match is None:
        raise ValueError("Use HH:MM:SS.mmm")
    hours, minutes, seconds, ms = map(int, match.groups())
    if minutes >= 60 or seconds >= 60:
        raise ValueError("Minutes and seconds must be below 60")
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + ms


def timestamp(value):
    hours, rest = divmod(value, 3600000)
    minutes, rest = divmod(rest, 60000)
    seconds, ms = divmod(rest, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{ms:03d}"


def main():
    parser = argparse.ArgumentParser(description="Shift a synthetic subtitle cue.")
    parser.add_argument("start")
    parser.add_argument("end")
    parser.add_argument("offset_ms", type=int)
    args = parser.parse_args()
    try:
        start, end = milliseconds(args.start), milliseconds(args.end)
        if end <= start:
            raise ValueError("End must follow start")
        if start + args.offset_ms < 0:
            raise ValueError("Shifted start cannot be negative")
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{timestamp(start + args.offset_ms)} --> {timestamp(end + args.offset_ms)}")


if __name__ == "__main__":
    main()
