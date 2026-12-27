"""Command-line interface for creator-upload-pack."""

from __future__ import annotations

import argparse
import sys

from .pack import build_pack


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="creator-upload-pack",
        description="Generate a YouTube upload pack (titles, description, "
        "tags, hashtags, checklist) from a video topic.",
    )
    parser.add_argument("topic", help="video topic, e.g. 'counting 1 to 5 for kids'")
    parser.add_argument("--channel", default="", help="channel name to include in titles")
    parser.add_argument(
        "--audience", default="everyone", help="who the video is for, e.g. 'toddlers and preschoolers'"
    )
    parser.add_argument(
        "-o", "--output", default="", help="write the pack to this Markdown file instead of stdout"
    )
    args = parser.parse_args(argv)

    try:
        pack = build_pack(args.topic, channel=args.channel, audience=args.audience)
    except ValueError as exc:
        parser.error(str(exc))
        return 2

    text = pack.to_markdown()
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote upload pack to {args.output}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
