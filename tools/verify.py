"""Verify the distributed presentation skill and its local references."""
from pathlib import Path
import re
import sys
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def verify_png(path):
    """Check PNG checksums, then reopen and decode the image pixels."""
    try:
        with Image.open(path) as image:
            if image.format != "PNG":
                raise ValueError("expected PNG")
            image.verify()
        with Image.open(path) as image:
            image.load()
    except (OSError, ValueError, SyntaxError) as error:
        return f"{path.name}: invalid PNG ({error})"
    return None


def verify(root):
    errors = []
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", skill, re.S)
    if not frontmatter or not re.search(r"^name: presentation-design$", frontmatter[1], re.M) or not re.search(r"^description: .+", frontmatter[1], re.M):
        errors.append("SKILL.md needs the distributed skill name and description")
    ui = root / "agents/openai.yaml"
    if not ui.is_file() or not all(
        re.search(r"^[ \t]*" + key + r":[ \t]*(?:\"[^\"\r\n]+\"|'[^'\r\n]+'|[^ \t\r\n'\"#][^\r\n]*)", ui.read_text(encoding="utf-8"), re.M)
        for key in ("display_name", "short_description", "default_prompt")
    ):
        errors.append("agents/openai.yaml needs display_name, short_description and default_prompt")
    catalogue = root / "references/layouts.md"
    advertised = re.search(r"\b(\d+) ways\b", (root / "README.md").read_text(encoding="utf-8"))
    if not catalogue.is_file():
        errors.append("Missing layout catalogue")
    else:
        sections = re.split(r"^## .+$", catalogue.read_text(encoding="utf-8"), flags=re.M)[1:]
        count = 0
        for section in sections:
            positions = re.findall(r"^\|\s*((?:Top|Bottom) (?:left|right))\s*\|", section, re.M | re.I)
            if len(positions) != 4 or len({position.lower() for position in positions}) != 4:
                errors.append("Each catalogue sheet needs four distinct positions")
            count += len(positions)
        if not sections or (advertised and count != int(advertised[1])):
            errors.append("Catalogue layout count does not match README")
    for document in sorted(root.rglob("*.md")):
        if ".git" in document.parts:
            continue
        for target in re.findall(r"!?\[[^\]\n]*\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            path = (document.parent / target.split("#")[0]).resolve()
            if not path.is_relative_to(root.resolve()) or not path.is_file():
                errors.append(f"{document.relative_to(root)}: missing or external reference {target}")
    for image in sorted((root / "references").glob("*.png")):
        problem = verify_png(image)
        if problem:
            errors.append(problem)
    return errors


if __name__ == "__main__":
    problems = verify(ROOT)
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        sys.exit(1)
    print("Skill metadata, local Markdown references and PNG integrity passed.", flush=True)
    sys.path.insert(0, str(ROOT))
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    if not suite.countTestCases():
        sys.exit("No verification regression tests discovered.")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(not result.wasSuccessful())
