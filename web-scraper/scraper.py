"""
网页爬虫工具
抓取指定网站的商品数据，清洗后导出 Excel。
演示站点：books.toscrape.com —— 专为爬虫练习提供的合法站点，可放心抓取。
用法见 README.md
"""
import argparse
from pathlib import Path

import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE = "https://books.toscrape.com/catalogue/page-{n}.html"
STAR_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
HEADERS = {"User-Agent": "Mozilla/5.0 (demo scraper) books-scraper/1.0"}


def fetch_page(n: int):
    resp = requests.get(BASE.format(n=n), headers=HEADERS, timeout=15)
    resp.encoding = resp.apparent_encoding  # 服务器未声明 charset，按内容自动探测，避免 £ 变 Â£
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")
    rows = []
    for art in soup.select("article.product_pod"):
        title = art.h3.a["title"]
        price = art.select_one(".price_color").get_text(strip=True)
        instock = art.select_one(".instock")
        stock = instock.get_text(strip=True) if instock else ""
        rating = art.select_one(".star-rating")["class"][1]
        rows.append({
            "书名": title,
            "价格": price,
            "库存": stock,
            "评分(1-5)": STAR_MAP.get(rating, 0),
            "来源页": n,
        })
    return rows


def main():
    ap = argparse.ArgumentParser(description="抓取图书数据并导出 Excel")
    ap.add_argument("--pages", type=int, default=5, help="抓取页数（每页 20 本）")
    ap.add_argument("--output", default="books.xlsx", help="输出 Excel 文件")
    args = ap.parse_args()

    all_rows = []
    for n in range(1, args.pages + 1):
        rows = fetch_page(n)
        print(f"第 {n} 页：抓到 {len(rows)} 条")
        all_rows.extend(rows)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(all_rows).to_excel(out, index=False)
    print(f"共 {len(all_rows)} 条 -> {out}")


if __name__ == "__main__":
    main()
