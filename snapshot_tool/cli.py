import os
from pathlib import Path
import fnmatch

# -----EDIT:output file name, target type, prompt
OUTPUT_FILE = "snapshot.md"
TARGET_FILE_TYPE = {".py", ".md", ".txt"}
REVIEW_PROMPT = """
# Review Prompt
以下はプロジェクトのスナップショットです。
次の観点でレビューしてください。

- ディレクトリ構成と責務分離は適切か
- 命名は一貫しているか
- テストしやすい構造になっているか
- 改善案があれば具体的に提示すること

---
"""

# -----EDIT:current dir
cwd = Path.cwd()
cwd_path = Path(cwd)
tree = []
files = []


# -----create ignore dirs and filename patterns
def load_gitignore(root):
    gitignore = root / ".gitignore"
    exclude_dirs = {".git", "venv", ".pytest_cache"}
    patterns = [OUTPUT_FILE, Path(__file__).name]

    if gitignore.exists():
        for line in gitignore.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.endswith("/"):
                exclude_dirs.add(line[:-1])
            else:
                patterns.append(line)
    return exclude_dirs, patterns


def is_ignored(fullpath, root, exclude_dirs, patterns):
    rel = str(fullpath.relative_to(root))

    if fullpath.is_dir() and fullpath.name in exclude_dirs:
        return True
    for p in patterns:
        if fnmatch.fnmatch(rel, p):
            return True
    return False


def make_tree(rootpath, prefix="", root=None, exclude_dirs=None, patterns=None):
    if root is None:
        root = rootpath

    names = os.listdir(rootpath)
    filecount = len(names)

    for i, name in enumerate(names):
        fullpath = Path(rootpath) / name
        is_last = i == filecount - 1
        connector = "└─ " if is_last else "├─ "

        # 除外判定
        if is_ignored(fullpath, root, exclude_dirs, patterns):
            continue

        # ツリー追加
        tree.append(prefix + connector + name + ("/" if fullpath.is_dir() else ""))

        # ファイル一覧へPathオブジェクト追加
        if fullpath.is_file() and (
            fullpath.suffix in TARGET_FILE_TYPE or fullpath.name == ".gitignore"
        ):
            files.append(fullpath.relative_to(cwd))

        # ディレクトリなら再帰
        if fullpath.is_dir():
            # 親が続くなら │ を、終わっているなら空白を追加
            next_prefix = prefix + ("   " if is_last else "│  ")
            make_tree(
                fullpath,
                next_prefix,
                root,
                exclude_dirs=exclude_dirs,
                patterns=patterns,
            )


def build_snapshot_md(tree_lines, files):
    md = []
    md.append("# Project Snapshot\n")

    # prompt
    md.append(REVIEW_PROMPT)

    # tree
    md.append("## Directory Tree\n")
    md.append("```text")
    md.append(f".{cwd_path.name}/")
    md.extend(tree_lines)
    md.append("```")
    md.append("")

    # files
    md.append("## Files\n")

    for f in files:
        md.append(f"### {f}")
        md.append("```" + ("python " if f.suffix == ".py" else "text"))
        try:
            full = cwd / f
            md.append(full.read_text(encoding="utf-8"))
        except:
            md.append("[could not read file]")
        md.append("```")
        md.append("")
    return "\n".join(md)


# ------run
def main():
    exclude_dirs, patterns = load_gitignore(cwd)
    make_tree(cwd, exclude_dirs=exclude_dirs, patterns=patterns)
    snapshot_text = build_snapshot_md(tree, files)
    with open("snapshot.md", "w", encoding="utf-8") as f:
        f.write(snapshot_text)
    print("Snapshot.md generated")
