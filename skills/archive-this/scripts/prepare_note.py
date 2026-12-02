#!/usr/bin/env python3
"""
prepare_note.py: deterministic save-mechanics for the Archive This skill.

Computes the filename and machine metadata of a vault note from the real
system clock, so every note is named and dated the same way. The model never
invents the schema, timestamp, date or filename; the synthesis (title,
summary, body) follows references/protocol.md.

Call it before writing the note, splice the returned `frontmatter` string
verbatim into the YAML block, and write the complete note in one pass
straight into the saved file.

Usage:
    python3 prepare_note.py --title "Some Title" --tz "Asia/Tokyo"

Prints one JSON object to stdout:
    {
      "filename": "2026-08-20_09-15-03__some-title.md",
      "frontmatter": "schema: \"durable-note/1\"\ntimestamp: \"...\"\ndate: \"...\"\n"
    }

Insert `frontmatter` verbatim immediately after the note's opening `---`
line, ahead of the `title:`/`location:`/`types:`/etc. fields per
references/protocol.md. `filename` is already slugified and timestamped.

This script does not check the vault for an existing file of the same name.
Collision-checking is the caller's job: per SKILL.md step 4, look for the
computed filename in the vault folder before saving, and don't overwrite.
"""
import argparse
import json
import re
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

DEFAULT_TZ = "UTC"


def slugify(value: str) -> str:
    """Strip accents, lowercase,
    collapse runs of non-letter/non-digit to single hyphens, trim, cap at
    100 chars (trimming back to the nearest hyphen within the last 20 chars
    rather than cutting mid-word), fall back to 'note' if empty."""
    if not value or not value.strip():
        return "note"

    normalized = unicodedata.normalize("NFD", value)
    without_marks = "".join(c for c in normalized if unicodedata.category(c) != "Mn")
    lowered = without_marks.lower()
    slug = re.sub(r"[^\w]+", "-", lowered, flags=re.UNICODE)
    # \w includes underscore, which is not a letter or digit:
    # normalize underscores to hyphens too.
    slug = slug.replace("_", "-")
    slug = re.sub(r"-{2,}", "-", slug).strip("-")

    if not slug:
        return "note"

    max_len = 100
    if len(slug) > max_len:
        slug = slug[:max_len].rstrip("-")
        last_hyphen = slug.rfind("-")
        if last_hyphen >= max_len - 20:
            slug = slug[:last_hyphen]

    return slug or "note"


def build_fields(title: str, tz: str = DEFAULT_TZ) -> tuple[str, str]:
    now = datetime.now(ZoneInfo(tz))
    timestamp = now.strftime("%Y-%m-%dT%H:%M:%S%z")
    timestamp = timestamp[:-2] + ":" + timestamp[-2:]  # zzz -> +02:00 style
    human_date = now.strftime("%A, %-d %B %Y at %H:%M:%S") + f" ({now.strftime('%Z')}, UTC{now.strftime('%z')[:3]}:{now.strftime('%z')[3:]})"

    slug = slugify(title)
    filename = now.strftime("%Y-%m-%d_%H-%M-%S") + "__" + slug + ".md"

    frontmatter = (
        'schema: "durable-note/1"\n'
        f'timestamp: "{timestamp}"\n'
        f'date: "{human_date}"\n'
    )
    return filename, frontmatter


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--title", required=True, help="The note's title (used for the slug and filename)")
    parser.add_argument("--tz", default=DEFAULT_TZ, help="The user's IANA time zone, e.g. Asia/Tokyo (default UTC)")
    args = parser.parse_args()

    filename, frontmatter = build_fields(args.title, args.tz)
    print(json.dumps({"filename": filename, "frontmatter": frontmatter}))


if __name__ == "__main__":
    main()
