# 网页爬虫工具

> 一句话：抓取指定网站的商品/列表数据，清洗后导出成规整的 Excel。

## 解决什么问题

雇主常发的活：把某个网站的商品名、价格、库存、评分抓下来整理成表格，做市场调研或比价。手工复制粘贴又慢又错，这个脚本自动抓、清洗、导出。

## 演示站点

[books.toscrape.com](https://books.toscrape.com) —— 一个**专门为爬虫练习搭的合法沙箱站点**，可以放心抓，不踩反爬和法律红线。换成真实目标站点时，解析逻辑按目标网页结构改即可。

## 使用

```bash
pip install requests beautifulsoup4 lxml pandas openpyxl
python scraper.py --pages 10 --output books.xlsx
```

| 参数 | 说明 |
|---|---|
| `--pages` | 抓取页数，每页 20 条，默认 5 |
| `--output` | 输出 Excel 文件名，默认 books.xlsx |

## 输出字段

书名 / 价格 / 库存 / 评分(1-5) / 来源页

## 换站点怎么改

解析逻辑集中在 `fetch_page()`：换目标网站时，把 `BASE` 改成目标分页 URL，再用浏览器的「检查元素」找到列表项的 CSS 选择器（演示里是 `article.product_pod`），替换进去即可。

## 技术栈

Python + requests + BeautifulSoup4 + lxml + pandas
