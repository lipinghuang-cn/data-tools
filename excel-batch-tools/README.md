# Excel 批处理工具

> 一句话：把一堆 Excel/CSV 自动合并成一张干净的总表，再按指定列生成统计报表。

## 解决什么问题

派单里最常见的活：雇主给你 10 个分公司的销售表，让你合并成一张总表、清理脏数据、再按产品汇总。手工干半天，这个脚本几秒。

## 功能

- 合并目录下所有 `.xlsx` / `.xls` / `.csv`，自动标注每行来源文件
- 自动清洗：删全空行、去重、统一列名（去前后空格）
- 按指定列生成报表：计数 / 求和 / 平均，三选一

## 使用

```bash
pip install pandas openpyxl
python excel_batch.py --input ./原始数据 --output ./结果 --group 产品 --agg sum
```

| 参数 | 说明 |
|---|---|
| `--input` | 输入目录，放满要合并的表 |
| `--output` | 输出目录 |
| `--group` | 报表分组列名，不填就只做合并清洗 |
| `--agg` | `count` / `sum` / `mean`，默认 count |

## 输出

- `merged.xlsx`：合并清洗后的总表
- `summary.xlsx`：分组统计报表（仅当指定 `--group` 时生成）

## 技术栈

Python + pandas + openpyxl
