"""
Excel 批处理工具
功能：
  1. 合并目录下所有 .xlsx / .xls / .csv 为一张总表
  2. 清洗：删除全空行、去重、统一列名（去前后空格）
  3. 报表：按指定列分组统计（计数 / 求和 / 平均）
用法见 README.md
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

SUPPORTED = {".xlsx", ".xls", ".csv"}


def read_one(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path)


def merge(input_dir: Path) -> pd.DataFrame:
    files = [p for p in input_dir.iterdir() if p.suffix.lower() in SUPPORTED]
    if not files:
        sys.exit(f"未在 {input_dir} 找到 Excel/CSV 文件")
    frames = []
    for f in files:
        df = read_one(f)
        df["__来源文件"] = f.name
        frames.append(df)
        print(f"  读取 {f.name}：{len(df)} 行")
    return pd.concat(frames, ignore_index=True)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    before = len(df)
    df = df.dropna(how="all").drop_duplicates()
    print(f"  清洗：{before} -> {len(df)} 行（删空行/去重）")
    return df


def report(df: pd.DataFrame, group_col: str, agg: str, out_path: Path):
    if group_col not in df.columns:
        print(f"警告：分组列「{group_col}」不存在，跳过报表")
        return
    numeric = df.select_dtypes(include="number").columns.tolist()
    if agg == "count":
        summary = df.groupby(group_col).size().reset_index(name="计数")
    elif agg == "sum":
        summary = df.groupby(group_col)[numeric].sum().reset_index()
    else:
        summary = df.groupby(group_col)[numeric].mean(numeric_only=True).reset_index()
    summary.to_excel(out_path, index=False)
    print(f"  报表已生成：{out_path.name}（{len(summary)} 组）")


def main():
    ap = argparse.ArgumentParser(description="Excel 批处理：合并、清洗、生成报表")
    ap.add_argument("--input", required=True, help="输入目录（放满 Excel/CSV）")
    ap.add_argument("--output", required=True, help="输出目录")
    ap.add_argument("--group", help="报表分组列名（不填则只合并清洗）")
    ap.add_argument("--agg", choices=["count", "sum", "mean"], default="count")
    args = ap.parse_args()

    in_dir, out_dir = Path(args.input), Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    merged = clean(merge(in_dir))
    merged_path = out_dir / "merged.xlsx"
    merged.to_excel(merged_path, index=False)
    print(f"已输出合并总表：{merged_path}（{len(merged)} 行）")

    if args.group:
        report(merged, args.group, args.agg, out_dir / "summary.xlsx")


if __name__ == "__main__":
    main()
