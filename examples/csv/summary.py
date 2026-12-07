"""按 team 汇总 UTF-8 CSV 中的整数 units，结果写入新文件。"""
import argparse
import csv
from pathlib import Path


def summarize(source, destination):
    totals = {}
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames or []
        if any(fields.count(name) != 1 for name in ("team", "units")):
            raise ValueError("表头须各含一个 team 和 units")
        # 编号也可能是整数。按列名取数量，才能在上游调整列顺序后保持结果正确。
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"第 {reader.line_num} 行的字段数与表头不一致")
            if not row["team"]:
                raise ValueError(f"第 {reader.line_num} 行缺少团队名")
            try:
                units = int(row["units"])
            except ValueError as exc:
                raise ValueError(f"第 {reader.line_num} 行的 units 须为整数") from exc
            team = row["team"]
            totals[team] = totals.get(team, 0) + units
    with destination.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["team", "total"])
        writer.writerows(sorted(totals.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path, help="一个尚未存在的 CSV 文件")
    args = parser.parse_args()
    try:
        summarize(args.source, args.destination)
    except FileExistsError:
        parser.exit(1, "输出文件已存在，请换一个文件名\n")
    except (ValueError, OSError, csv.Error) as error:
        parser.exit(1, f"{error}\n")
