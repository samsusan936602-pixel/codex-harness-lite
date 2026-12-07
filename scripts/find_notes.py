"""在仓库的 knowledge 目录中按关键词查找 Markdown 经验。"""
import argparse
from pathlib import Path


def find_notes(folder, terms):
    words = [word.casefold() for term in terms for word in term.split()]
    if not words:
        raise ValueError("请提供至少一个关键词")
    matches = []
    for path in sorted(folder.glob("*.md")):
        content = path.stem + "\n" + path.read_text(encoding="utf-8-sig")
        searchable = content.casefold()
        if all(word in searchable for word in words):
            matches.append(path)
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="+", help="文件名、标题或正文中的一个或多个词")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    folder = root / "knowledge"
    if not folder.is_dir():
        parser.exit(1, "找不到仓库的 knowledge 目录\n")
    try:
        matches = find_notes(folder, args.terms)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    for match in matches:
        print(match.relative_to(root).as_posix())
    if not matches:
        print("没有匹配的经验条目")


if __name__ == "__main__":
    main()
