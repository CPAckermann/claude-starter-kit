#!/usr/bin/env python3
"""Build one uploadable <name>.skill package (a zip file) per skill.

Usage:
  python3 build_skills.py --skills-dir <repo>/skills --out <dir> [--only name1,name2]

Each zip holds the folder entry `<name>/` and every file under the skill
folder as `<name>/...`, in sorted order with fixed timestamps, so the same
input always gives the same bytes. SKILL.md must start with YAML
frontmatter that has `name` (equal to the folder name) and `description`.

Python 3 standard library only.
"""

import argparse
import os
import re
import sys
import zipfile

SKIP_NAMES = {".DS_Store", "Thumbs.db", "__pycache__", ".git"}
SKIP_SUFFIXES = (".pyc", ".pyo", ".zip", ".skill")
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


class BuildError(Exception):
    pass


def read_frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = text.lstrip("﻿")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise BuildError(f"{path}: does not start with '---' frontmatter.")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise BuildError(f"{path}: frontmatter has no closing '---'.")
    fields = {}
    key = None
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            key, value = m.group(1), m.group(2).strip()
            if value in (">", "|", ">-", "|-"):
                value = ""
            fields[key] = value
        elif key and line.strip():
            # Continuation of a folded or multi-line value.
            fields[key] = (fields[key] + " " + line.strip()).strip()
    for k, v in fields.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            fields[k] = v[1:-1]
    return fields


def validate(skill_dir, name):
    skill_md = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(skill_md):
        raise BuildError(f"{name}: no SKILL.md in {skill_dir}.")
    fm = read_frontmatter(skill_md)
    if not fm.get("name"):
        raise BuildError(f"{name}: SKILL.md frontmatter has no name.")
    if fm["name"] != name:
        raise BuildError(f"{name}: frontmatter name is {fm['name']!r}, folder is {name!r}.")
    if not fm.get("description"):
        raise BuildError(f"{name}: SKILL.md frontmatter has no description.")
    return fm


def collect(skill_dir):
    """Return sorted (relative dir/file path, is_dir) under skill_dir."""
    entries = []
    for root, dirs, files in os.walk(skill_dir):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES)
        rel_root = os.path.relpath(root, skill_dir)
        if rel_root != ".":
            entries.append((rel_root.replace(os.sep, "/") + "/", True))
        for fn in sorted(files):
            if fn in SKIP_NAMES or fn.endswith(SKIP_SUFFIXES):
                continue
            rel = os.path.join(rel_root, fn) if rel_root != "." else fn
            entries.append((rel.replace(os.sep, "/"), False))
    return sorted(entries)


def build_one(skill_dir, name, out_dir):
    validate(skill_dir, name)
    out_path = os.path.join(out_dir, f"{name}.skill")
    tmp_path = out_path + ".tmp"
    with zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as z:
        info = zipfile.ZipInfo(f"{name}/", FIXED_TIME)
        info.external_attr = (0o40755 << 16) | 0x10
        z.writestr(info, b"")
        for rel, is_dir in collect(skill_dir):
            arc = f"{name}/{rel}"
            info = zipfile.ZipInfo(arc, FIXED_TIME)
            if is_dir:
                info.external_attr = (0o40755 << 16) | 0x10
                z.writestr(info, b"")
            else:
                with open(os.path.join(skill_dir, rel), "rb") as f:
                    data = f.read()
                info.external_attr = 0o100644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, data)
    os.replace(tmp_path, out_path)
    return out_path


def main(argv=None):
    p = argparse.ArgumentParser(description="Build one zip per skill.")
    p.add_argument("--skills-dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--only", help="comma-separated skill names (default: all)")
    a = p.parse_args(argv)

    try:
        if not os.path.isdir(a.skills_dir):
            raise BuildError(f"skills folder not found: {a.skills_dir}")
        available = sorted(
            d for d in os.listdir(a.skills_dir)
            if os.path.isdir(os.path.join(a.skills_dir, d)) and d not in SKIP_NAMES
        )
        if a.only:
            wanted = [n.strip() for n in a.only.split(",") if n.strip()]
            unknown = [n for n in wanted if n not in available]
            if unknown:
                raise BuildError(
                    "unknown skill(s): " + ", ".join(unknown)
                    + ". Available: " + ", ".join(available)
                )
        else:
            wanted = available
        os.makedirs(a.out, exist_ok=True)
        for name in wanted:
            path = build_one(os.path.join(a.skills_dir, name), name, a.out)
            print(path)
        return 0
    except (BuildError, OSError) as e:
        print(f"build_skills: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
