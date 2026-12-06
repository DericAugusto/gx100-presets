"""Repository hygiene: every file reference in the documents resolves, and no personal path is written."""
import os
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCAL_DIRS = {".git", "out", "local", "backups", "manuals", "__pycache__"}  # local only, gitignored
LOCAL_PATHS = ("backups/", "out/", "local/", "knowledge/manuals")
TEXT_SUFFIXES = {".md", ".py", ".json", ".svg", ".txt"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CODE = re.compile(r"`([^`\s]+)`")
PATH_STARTS = ("docs/", "knowledge/", "rigs/", "presets/", "spec/", "tools/", "tests/", "../")
PATH_ENDS = (".md", ".json", ".py", ".tsl", ".svg")
PLACEHOLDER = re.compile(r"[<>*{}]|\.\.\.|DATE|LIBRARY|Uxx|OUT\.|IN\.|BACKUP|PRESETS\.json")
PERSONAL = re.compile(r"/home/[a-z]|/Users/[A-Za-z]|/mnt/c/Users/(?!<)|[A-Z]:\\Users\\(?!<)")


def repo_files(suffixes):
  """Yield the repository files with one of the suffixes, skipping local-only folders."""
  for folder, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in LOCAL_DIRS]
    for name in files:
      path = pathlib.Path(folder) / name
      if path.suffix in suffixes:
        yield path


def _references(text):
  """Yield ``(path, kind)`` for markdown links and for file paths written in backticks."""
  for target in LINK.findall(text):
    yield target, "link"
  for target in CODE.findall(LINK.sub("", text)):  # link texts are not references
    if target.startswith(PATH_STARTS) or target.endswith(PATH_ENDS):
      yield target, "code"


def broken_references(path):
  """Return the references of a markdown file that point to no file or folder.

  Links resolve from the file's folder. Paths in backticks resolve from the file's folder or the
  repository root; a bare file name may also name a file below the file's folder (a table of a
  sub-folder). External links, anchors, placeholders and local-only paths are skipped.
  """
  broken = []
  for target, kind in _references(path.read_text(encoding="utf-8")):
    target = target.split("#")[0].rstrip(":.,")
    if (not target or re.match(r"[a-z]+:", target) or PLACEHOLDER.search(target)
        or target.startswith(("/", "%")) or target.lstrip("./").startswith(LOCAL_PATHS)
        or (target.startswith(".") and "/" not in target) or target == "URL"):
      continue
    candidates = [path.parent / target]
    if kind == "code":
      candidates.append(ROOT / target)
      if "/" not in target:
        candidates += path.parent.rglob(target)
    if not any(candidate.exists() for candidate in candidates):
      broken.append(f"{kind} {target}")
  return broken


class RepositoryTest(unittest.TestCase):
  """Hygiene checks over every committed text file."""

  def test_references_resolve(self):
    """Every link and file path written in a markdown file points to an existing file."""
    for path in repo_files({".md"}):
      with self.subTest(file=str(path.relative_to(ROOT))):
        self.assertEqual(broken_references(path), [])

  def test_no_personal_paths(self):
    """No file holds a path of a personal computer (home folders, Windows user folders)."""
    for path in repo_files(TEXT_SUFFIXES):
      if path == pathlib.Path(__file__):
        continue
      with self.subTest(file=str(path.relative_to(ROOT))):
        self.assertIsNone(PERSONAL.search(path.read_text(encoding="utf-8", errors="ignore")))


if __name__ == "__main__":
  unittest.main()
