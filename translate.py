#!/usr/bin/env python3
"""Keeps the translations of the documents in en/ up to date.

Has Claude translate every document that has no translation yet, or whose English version has changed
since. There is a folder for each language; to add one, create its folder and run this again.

    python3 translate.py            # needs Claude Code (https://claude.com/claude-code), logged in
    python3 translate.py --check    # only lists what is missing or out of date
"""

import collections
import concurrent.futures
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
MODEL = "claude-opus-5-5"
ATTEMPTS = 3
TIMEOUT_SECONDS = 600
DOCUMENTS_AT_ONCE = 8

INSTRUCTIONS = """You translate the documents of Akatsuki, a private server for the rhythm game osu!, for players who speak the language you are given.

- Write what a fluent writer would write: natural and easy to understand, with the informal form of address if the language has one. Never translate word by word.
- Some documents are rules and policies. Keep their meaning exact, and neither add nor leave out anything.
- Name things of the game the way the official osu! website does in that language, and things of Windows, macOS and Discord the way they do in that language. If people need to find something that is only there in English, such as an option of the patcher, give the English name too.
- Keep names: Akatsuki, osu!, Bancho, Aika, Relax, Autopilot.
- Keep the Markdown as it is: the same headings, lists, lines and emphasis in the same places, and every link's address, every `code` and every <placeholder> unchanged. Keep numbers as digits, and years in the Gregorian calendar.
- *Emphasis* only works next to a space or punctuation, so leave it out inside Chinese or Japanese sentences.
- If you get an older translation, it belongs to an older version of the English document. Keep its wording where it still fits, and bring the rest up to date.
"""

ANSWER = {
    "type": "object",
    "properties": {"title": {"type": "string"}, "text": {"type": "string"}},
    "required": ["title", "text"],
    "additionalProperties": False,
}


class Document:
    def __init__(self, path: pathlib.Path) -> None:
        self.raw = path.read_bytes()
        _, header, self.text = self.raw.decode().split("---\n", 2)
        self.header = dict(line.split(": ", 1) for line in header.splitlines())
        self.title = self.header["title"].strip('"')
        # The website compares this with the reference_version of the translations.
        self.version = hashlib.md5(self.raw).hexdigest()


def parts(text: str) -> dict[str, list[str]]:
    """Returns what a translation has to have in common with the English text."""
    return {
        "addresses of links": sorted(re.findall(r"\]\(([^)]*)\)", text)),
        "code": sorted(re.findall(r"`[^`]+`", text)),
        "placeholders": sorted(re.findall(r"<[^>]*>", text)),
        "headings": [h for h in re.findall(r"^(#+) ", text, re.M)],
        "list items": re.findall(r"^\s*[-*] ", text, re.M),
        "lines between sections": re.findall(r"^-{3,}$", text, re.M),
    }


def mistakes(english: str, translated: str) -> list[str]:
    found = []
    want, got = parts(english), parts(translated)
    for name in want:
        if collections.Counter(want[name]) != collections.Counter(got[name]):
            found.append(f"the {name} should be {want[name]}, but are {got[name]}")
    missing = set(re.findall(r"\d+", english)) - set(re.findall(r"\d+", translated))
    if missing:
        found.append(f"these numbers are missing: {sorted(missing)}")
    return found


def translate(language: str, name: str) -> None:
    english = Document(ROOT / "en" / name)
    path = ROOT / language / name
    question = {"language": language, "title": english.title, "text": english.text}
    if path.exists():
        older = Document(path)
        question["older_translation"] = {"title": older.title, "text": older.text}
    for _ in range(ATTEMPTS):
        answer = ask(question)
        found = mistakes(english.text, answer["text"])
        if not found:
            break
        question["your_last_attempt"] = answer["text"]
        question["mistakes_in_your_last_attempt"] = found
    else:
        raise ValueError(f"no usable translation after {ATTEMPTS} attempts: {found}")
    title = json.dumps(answer["title"], ensure_ascii=False)
    path.write_text(
        f"---\ntitle: {title}\nreference_version: {english.version}\n---\n\n{answer['text'].strip()}\n",
        encoding="utf-8",
    )


def ask(question: dict[str, object]) -> dict[str, str]:
    result = subprocess.run(
        ["claude", "--print", "--model", MODEL, "--system-prompt", INSTRUCTIONS]
        + ["--json-schema", json.dumps(ANSWER), "--output-format", "json", "--tools", ""]
        + ["--setting-sources", "", "--strict-mcp-config", "--no-session-persistence"],
        input=json.dumps(question, ensure_ascii=False),
        capture_output=True,
        text=True,
        timeout=TIMEOUT_SECONDS,
    )
    if result.returncode != 0:
        raise RuntimeError(f"claude failed: {result.stdout[-500:]}{result.stderr[-500:]}")
    return json.loads(result.stdout)["structured_output"]


def outdated() -> list[tuple[str, str]]:
    folders = [p.name for p in ROOT.iterdir() if p.is_dir()]
    languages = [name for name in folders if name != "en" and not name.startswith((".", "_"))]
    found = []
    for name in sorted(p.name for p in (ROOT / "en").glob("*.md")):
        version = Document(ROOT / "en" / name).version
        for language in sorted(languages):
            path = ROOT / language / name
            if not path.exists() or Document(path).header.get("reference_version") != version:
                found.append((language, name))
    return found


def main() -> int:
    todo = outdated()
    if "--check" in sys.argv:
        for language, name in todo:
            print(f"{language}/{name} is missing or out of date (run: python3 translate.py)")
        return 1 if todo else 0

    failed = 0
    with concurrent.futures.ThreadPoolExecutor(DOCUMENTS_AT_ONCE) as pool:
        running = {pool.submit(translate, *document): "/".join(document) for document in todo}
        for done in concurrent.futures.as_completed(running):
            error = done.exception()
            print(running[done], f"failed: {error}" if error else "done", flush=True)
            failed += error is not None
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
