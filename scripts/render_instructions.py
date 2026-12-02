#!/usr/bin/env python3
"""Render the global instructions template from My setup.md.

Usage:
  python3 render_instructions.py --template <template.md> --setup <My setup.md> --out <file> [--date YYYY-MM-DD]
  python3 render_instructions.py --check

My setup.md holds one `key: value` per line. Headings, blank lines and
`#` comments after a value are ignored. The template uses {{PLACEHOLDER}}
values and conditional blocks {{#IF NAME}}...{{/IF NAME}} (NAME is CODE,
GITHUB_BACKUP or VAULT; CODE is always true and an older `writes_code` key
is ignored). Blocks may span lines or sit inside a line. An optional
`vault_drive_folder_id` key turns {{VAULT_RULE}} into the Google Drive route.
The renderer fails on anything left in double braces.

Python 3 standard library only.
"""

import argparse
import datetime
import os
import re
import sys
from urllib.parse import quote

CONDITIONS = ("CODE", "GITHUB_BACKUP", "VAULT")
PLACEHOLDERS = (
    "KIT_VERSION", "RENDER_DATE", "PROJECTS_PATH", "PROJECTS_NAME",
    "AI_PROJECT_PATH", "SKILLS_PATH", "INSTRUCTIONS_PATH", "SYNC_NOTE",
    "CODE_PATH", "GITHUB_ACCOUNT", "VAULT_PATH", "VAULT_RULE", "LANGUAGE_RULE",
    "CURRENCY_RULE", "LINK_RULE",
)

KEY_LINE = re.compile(r"^\s*(?:[-*]\s+)?`?([A-Za-z_][A-Za-z0-9_]*)`?\s*:\s*(.*?)\s*$")
BLOCK = re.compile(r"\{\{#IF ([A-Z_]+)\}\}(.*?)\{\{/IF \1\}\}", re.DOTALL)
PLACEHOLDER = re.compile(r"\{\{([A-Z_]+)\}\}")

# Sentinels used while removing or unwrapping blocks.
GONE = "\x00"   # a removed block was here
WRAP = "\x01"   # a kept block's marker was here

# Pipes, slashes and dashes are left alone: they belong to tables, paths and lists.
SEPARATORS = (",", ";", "&")
TRAILING_WORDS = ("and", "or")
CLOSERS = (".", ",", ";", ":", ")", "]", "!", "?")


class RenderError(Exception):
    pass


# ---------------------------------------------------------------- setup file

def parse_setup_text(text):
    """Return a dict of key -> value from My setup.md text."""
    values = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        m = KEY_LINE.match(line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2)
        # A comment starts at a '#' that begins the value or follows whitespace.
        value = re.sub(r"(^|\s)#.*$", "", value).strip()
        # Tolerate `value`, "value" and 'value'.
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "`\"'":
            value = value[1:-1].strip()
        values[key] = value
    return values


def yes(values, key):
    return values.get(key, "").strip().lower() in ("yes", "y", "true", "1")


def join_path(base, *parts, windows):
    sep = "\\" if windows else "/"
    base = base.rstrip("\\/") if len(base) > 1 else base
    if windows and re.fullmatch(r"[A-Za-z]:", base):
        base += "\\"
        return base + sep.join(parts)
    return sep.join([base] + list(parts))


def link_rule(projects_path, windows):
    if windows:
        fwd = projects_path.replace("\\", "/").rstrip("/")
        encoded = quote(fwd, safe="/:")
        example = f"computer://{encoded}/Example/File%20name.md"
        return (
            "On my disk: `computer://` with two slashes, the drive letter, forward slashes, "
            f"percent-encoding: [`File name.md`]({example}). "
            "`computer:///C:/`, `file:///`, angle-bracket and bare links fail."
        )
    path = projects_path.rstrip("/") or "/"
    encoded = quote(path, safe="/")
    example = f"computer://{encoded}/Example/File%20name.md"
    return (
        "On my disk: `computer://` followed by the absolute path (it starts with `/Users/`, "
        f"so three slashes in all), percent-encoded: [`File name.md`]({example}). "
        "If a link fails, say so and record the working form in my AI project's `Decisions.md`. "
        "`file:///`, angle-bracket and bare links fail."
    )


def derive(values, render_date):
    """Return (placeholder values, condition flags)."""
    computer = values.get("computer", "").strip().lower()
    if computer not in ("windows", "mac"):
        raise RenderError(
            f"My setup.md: 'computer' must be windows or mac (found {values.get('computer', 'nothing')!r})."
        )
    windows = computer == "windows"
    projects = values.get("projects_path", "").strip()
    if not projects:
        raise RenderError("My setup.md: 'projects_path' is empty.")
    projects_name = re.split(r"[\\/]", projects.rstrip("\\/"))[-1]
    ai_project = join_path(projects, "AI", windows=windows)

    language = values.get("reply_language", "mine").strip().lower()
    if language == "english":
        language_rule = "Reply in English unless I write in another language."
    elif language in ("mine", ""):
        language_rule = "Reply in my language."
    else:
        raise RenderError(f"My setup.md: 'reply_language' must be mine or english (found {language!r}).")
    correspondence = values.get("correspondence_language", "").strip()
    if correspondence.lower() in ("none", "no"):
        correspondence = ""
    if not correspondence and yes(values, "german_correspondence"):
        correspondence = "German"  # older setups
    if correspondence:
        name = correspondence[0].upper() + correspondence[1:]
        if name.lower() == "german":
            language_rule += " German correspondence: Sie, German number and date conventions."
        else:
            language_rule += (
                f" {name} correspondence: that language's formal address"
                " and its number and date conventions."
            )

    currencies = values.get("currency_examples", "").strip()
    currency_rule = f"ISO 4217 code ({currencies})" if currencies else "ISO 4217 code"

    sync = values.get("sync_service", "").strip()
    sync_note = "" if sync.lower() in ("", "none", "no") else f", synced with {sync}"

    if not values.get("code_path", "").strip():
        raise RenderError("My setup.md: 'code_path' is empty.")

    vault_path = values.get("vault_path", "").strip() or join_path(
        projects, "Knowledge vault", "Notes", windows=windows)
    drive_id = values.get("vault_drive_folder_id", "").strip()
    if drive_id.lower() in ("none", "no"):
        drive_id = ""
    if drive_id and not re.fullmatch(r"[A-Za-z0-9_-]+", drive_id):
        raise RenderError(
            f"My setup.md: 'vault_drive_folder_id' must be a Google Drive folder ID (found {drive_id!r})."
        )
    if drive_id:
        vault_rule = (
            "Worth keeping without a natural format: /archive-this (vault: Google Drive folder ID "
            f"`{drive_id}`, `{vault_path}`; save through the Google Drive connector)."
        )
    else:
        vault_rule = f"Worth keeping without a natural format: /archive-this (vault: `{vault_path}`)."

    # Code is always included; an older `writes_code` key is accepted and ignored.
    flags = {
        "CODE": True,
        "GITHUB_BACKUP": yes(values, "github_backup") and bool(values.get("github_account", "").strip()),  # no account yet: rule omitted until one exists
        "VAULT": yes(values, "vault"),
    }
    out = {
        "KIT_VERSION": values.get("kit_version", "").strip(),
        "RENDER_DATE": render_date,
        "PROJECTS_PATH": projects,
        "PROJECTS_NAME": projects_name,
        "AI_PROJECT_PATH": ai_project,
        "SKILLS_PATH": join_path(ai_project, "Claude Skills", windows=windows),
        "INSTRUCTIONS_PATH": join_path(ai_project, "Global Instructions", windows=windows),
        "SYNC_NOTE": sync_note,
        "CODE_PATH": values.get("code_path", "").strip(),
        "GITHUB_ACCOUNT": values.get("github_account", "").strip(),
        "VAULT_PATH": vault_path,
        "VAULT_RULE": vault_rule,
        "LANGUAGE_RULE": language_rule,
        "CURRENCY_RULE": currency_rule,
        "LINK_RULE": link_rule(projects, windows),
    }
    return out, flags


# ---------------------------------------------------------------- template

def _apply_blocks(text, flags):
    while True:
        m = BLOCK.search(text)
        if not m:
            break
        name = m.group(1)
        if name not in flags:
            raise RenderError(f"Template: unknown condition {{{{#IF {name}}}}}.")
        if flags[name]:
            repl = WRAP + m.group(2) + WRAP
        else:
            repl = GONE
        text = text[: m.start()] + repl + text[m.end():]
    return text


def _clean_inline(line):
    """Remove GONE sentinels inside a line that keeps other text."""
    while GONE in line:
        i = line.index(GONE)
        left, right = line[:i], line[i + 1:]
        indent = len(left) - len(left.lstrip())
        lead, body = left[:indent], left[indent:]
        body_r = body.rstrip()
        right_l = right.lstrip()
        # Dangling separator before the gap.
        if right_l == "" or right_l[0] in CLOSERS or right_l[0] == GONE:
            stripped = True
            while stripped:
                stripped = False
                for sep in SEPARATORS:
                    if body_r.endswith(sep):
                        body_r = body_r[: -len(sep)].rstrip()
                        stripped = True
                for word in TRAILING_WORDS:
                    if re.search(r"(^|\s)" + word + r"$", body_r):
                        body_r = body_r[: -len(word)].rstrip()
                        stripped = True
            if body_r.endswith("(") and right_l.startswith(")"):
                body_r = body_r[:-1].rstrip()
                right_l = right_l[1:]
            body = body_r
            right = right_l
            if right and right[0] not in CLOSERS and body:
                right = " " + right
        # Dangling separator after the gap at the start of the content.
        elif body_r == "" or body_r.endswith(("(", "[")):
            for sep in SEPARATORS:
                if right_l.startswith(sep):
                    right_l = right_l[len(sep):].lstrip()
                    break
            body, right = body_r, right_l
        else:
            # Text on both sides: keep exactly one space.
            if body != body_r or right != right_l:
                body, right = body_r, " " + right_l
        line = lead + body + right
    return line


def _finish(text):
    lines = text.split("\n")
    out = []
    removed_at = []  # indexes in out where a whole-line removal happened
    for line in lines:
        had_gone = GONE in line
        had_wrap = WRAP in line
        if had_gone:
            residue = line.replace(GONE, "").replace(WRAP, "")
            if residue.strip() == "" or re.fullmatch(r"\s*[-*+]\s*|\s*\d+\.\s*", residue):
                removed_at.append(len(out))
                continue
            line = _clean_inline(line.replace(WRAP, ""))
        if had_wrap:
            residue = line.replace(WRAP, "")
            if residue.strip() == "":
                continue
            line = residue
        out.append(line)
    # A removal must not leave a blank line at the start of the file or two
    # blank lines in a row. Runs of blank lines elsewhere are collapsed too:
    # in Markdown two blank lines mean the same as one.
    final = []
    for i, line in enumerate(out):
        if line.strip() == "":
            if not final and i in removed_at:
                continue
            if final and final[-1].strip() == "":
                continue
        final.append(line)
    return "\n".join(final)


def render(template, values, render_date):
    subs, flags = derive(values, render_date)
    text = _apply_blocks(template, flags)
    stray = re.search(r"\{\{[#/]IF[^}]*\}\}", text)
    if stray:
        raise RenderError(f"Template: unmatched block marker {stray.group(0)}.")
    text = _finish(text)

    missing = []

    def sub(m):
        name = m.group(1)
        if name not in subs:
            return m.group(0)  # reported below as unresolved
        if subs[name] == "" and name not in ("SYNC_NOTE",):
            missing.append(name)
        return subs[name]

    text = PLACEHOLDER.sub(sub, text)
    if missing:
        names = ", ".join(sorted(set(missing)))
        raise RenderError(f"My setup.md has no value for: {names}.")
    if "{{" in text:
        bad = []
        for n, line in enumerate(text.splitlines(), 1):
            if "{{" in line:
                bad.append(f"  line {n}: {line.strip()[:100]}")
        raise RenderError("Unresolved '{{' left after rendering:\n" + "\n".join(bad))
    return text


# ---------------------------------------------------------------- check mode

SAMPLE_TEMPLATE = """# Global instructions
Kit {{KIT_VERSION}}, rendered {{RENDER_DATE}}.

## 1. Language
{{LANGUAGE_RULE}} Currency: {{CURRENCY_RULE}}.

## 2. Where things live
Projects: `{{PROJECTS_PATH}}`{{SYNC_NOTE}}, called {{PROJECTS_NAME}}. AI project: `{{AI_PROJECT_PATH}}`.
Skills: `{{SKILLS_PATH}}`. Instructions: `{{INSTRUCTIONS_PATH}}`.
Tools: files, skills{{#IF CODE}}, Git{{/IF CODE}}{{#IF VAULT}}, vault{{/IF VAULT}}.

{{#IF CODE}}
## 3. Code
Repositories live in `{{CODE_PATH}}`.{{#IF GITHUB_BACKUP}} Back them up to GitHub as {{GITHUB_ACCOUNT}}.{{/IF GITHUB_BACKUP}}
{{/IF CODE}}

{{#IF VAULT}}
## 4. Vault
Notes go to `{{VAULT_PATH}}`.
Rule: {{VAULT_RULE}}
{{/IF VAULT}}

## 6. Links
{{LINK_RULE}}

- one
{{#IF VAULT}}- vault item
{{/IF VAULT}}- three

| a | b |
|---|---|
{{#IF CODE}}| code | `{{CODE_PATH}}` |
{{/IF CODE}}| z | w |
"""

SAMPLE_SETUPS = {
    "windows": """# My setup
kit_version: 2026-11-01
computer: windows
projects_path: C:\\Users\\me\\Documents\\AI Projects   # where projects live
sync_service: OneDrive
code_path: C:\\Users\\me\\Code
github_backup: yes
github_account: example-user
vault: no
reply_language: mine
correspondence_language:
currency_examples: USD, GBP
""",
    "mac": """# My setup
kit_version: 2026-11-01
computer: mac
projects_path: /Users/me/Documents/AI Projects
sync_service: none
code_path: /Users/me/Code
github_backup: no
vault: yes
reply_language: english
correspondence_language: German
""",
    "legacy": """# My setup
kit_version: 2026-11-01
computer: mac
projects_path: /Users/me/AI Projects
sync_service: none
writes_code: no
code_path: /Users/me/Code
vault: no
german_correspondence: yes
""",
    "drive_vault": """# My setup
kit_version: 2026-11-01
computer: windows
projects_path: C:\\Users\\me\\AI Projects
code_path: C:\\Users\\me\\Code
vault: yes
vault_path: G:\\My Drive\\Knowledge vault\\Notes
vault_drive_folder_id: 0ExampleFolderId123_abc
""",
    "other_language": """# My setup
kit_version: 2026-11-01
computer: mac
projects_path: /Users/me/AI Projects
code_path: /Users/me/Code
vault: no
correspondence_language: french
currency_examples: EUR
""",
}


def run_check():
    results = {}
    for label, setup in SAMPLE_SETUPS.items():
        text = render(SAMPLE_TEMPLATE, parse_setup_text(setup), "2026-01-01")
        results[label] = text
        assert "{{" not in text and GONE not in text and WRAP not in text, label
        assert "\n\n\n" not in text, f"{label}: double blank line"
        assert not text.startswith("\n"), label
    w, m = results["windows"], results["mac"]
    assert "C:\\Users\\me\\Documents\\AI Projects\\AI\\Claude Skills" in w
    assert "computer://C:/Users/me/Documents/AI%20Projects/Example/File%20name.md" in w
    assert ", synced with OneDrive" in w and "called AI Projects" in w
    assert "correspondence:" not in w and "Reply in my language." in w
    assert "Currency: ISO 4217 code (USD, GBP)." in w
    assert "German correspondence: Sie, German number and date conventions." in m
    assert "Currency: ISO 4217 code." in m
    assert "German correspondence: Sie" in results["legacy"]
    assert ("French correspondence: that language's formal address and its number"
            " and date conventions.") in results["other_language"]
    assert "## 3. Code" in w and "example-user" in w and "## 4. Vault" not in w
    assert "Tools: files, skills, Git." in w
    assert "- one\n- three" in w
    assert "/Users/me/Documents/AI Projects/AI/Global Instructions" in m
    assert "computer:///Users/me/Documents/AI%20Projects/Example/File%20name.md" in m
    assert "`/Users/me/Documents/AI Projects`, called" in m
    assert "/Users/me/Documents/AI Projects/Knowledge vault/Notes" in m
    assert "## 3. Code" in m and "Repositories live in `/Users/me/Code`." in m
    assert "Back them up" not in m and "Tools: files, skills, Git, vault." in m
    # An old `writes_code: no` is ignored: code is always included.
    assert "## 3. Code" in results["legacy"] and "Back them up" not in results["legacy"]
    assert "Reply in English unless" in m
    assert ("Rule: Worth keeping without a natural format: /archive-this (vault: "
            "`/Users/me/Documents/AI Projects/Knowledge vault/Notes`).") in m
    d = results["drive_vault"]
    assert ("Rule: Worth keeping without a natural format: /archive-this (vault: Google Drive "
            "folder ID `0ExampleFolderId123_abc`, `G:\\My Drive\\Knowledge vault\\Notes`; save through "
            "the Google Drive connector).") in d
    assert "- one\n- vault item\n- three" in m
    assert "|---|---|\n| code | `C:\\Users\\me\\Code` |\n| z | w |" in w
    assert "|---|---|\n| code | `/Users/me/Code` |\n| z | w |" in m
    # Failure cases.
    for bad_tpl, bad_setup in (
        ("{{UNKNOWN}}", SAMPLE_SETUPS["mac"]),
        ("{{#IF CODE}}open", SAMPLE_SETUPS["mac"]),
        ("x", SAMPLE_SETUPS["mac"].replace("code_path: /Users/me/Code\n", "")),
        ("{{GITHUB_ACCOUNT}}", SAMPLE_SETUPS["mac"]),
        ("x", "computer: linux\nprojects_path: /x\n"),
        ("x", SAMPLE_SETUPS["mac"] + "vault_drive_folder_id: not an id/x\n"),
    ):
        try:
            render(bad_tpl, parse_setup_text(bad_setup), "2026-01-01")
        except RenderError:
            pass
        else:
            raise AssertionError(f"expected failure for {bad_tpl!r}")
    print("OK")


# ---------------------------------------------------------------- main

def main(argv=None):
    p = argparse.ArgumentParser(description="Render the global instructions from My setup.md.")
    p.add_argument("--template")
    p.add_argument("--setup")
    p.add_argument("--out")
    p.add_argument("--date", help="render date, YYYY-MM-DD (default today)")
    p.add_argument("--check", action="store_true", help="render a built-in sample and print OK")
    a = p.parse_args(argv)

    try:
        if a.check:
            run_check()
            return 0
        if not (a.template and a.setup and a.out):
            p.error("--template, --setup and --out are required (or use --check)")
        render_date = a.date or datetime.date.today().isoformat()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", render_date):
            raise RenderError(f"--date must be YYYY-MM-DD (found {render_date!r}).")
        with open(a.template, encoding="utf-8") as f:
            template = f.read()
        with open(a.setup, encoding="utf-8") as f:
            values = parse_setup_text(f.read())
        text = render(template, values, render_date)
        parent = os.path.dirname(os.path.abspath(a.out))
        os.makedirs(parent, exist_ok=True)
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"Rendered {a.out}")
        return 0
    except (RenderError, OSError) as e:
        print(f"render_instructions: {e}", file=sys.stderr)
        return 1
    except AssertionError as e:
        print(f"render_instructions --check FAILED: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
