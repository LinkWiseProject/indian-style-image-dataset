<p align="center"><a href="README.md">English</a> &nbsp;|&nbsp; <b>简体中文</b></p>

# 示例脚本使用说明

← [返回中文首页](../README_zh.md)

本目录下脚本默认直接读取 `demo/demo.sqlite3` 或 `demo/demo_metadata.parquet`，获取完整版数据集后将 `--db` 指向全量 `dataset.sqlite3` 即可无缝复用。

1. **命令行 SQLite 查询（仅依赖 Python 标准库）**：
   ```bash
   python examples/query_demo.py summary
   python examples/query_demo.py tags --group people
   python examples/query_demo.py search --no-people --min-aesthetic 4 --limit 10
   python examples/query_demo.py search --fts "stone OR dome OR brick"
   ```
2. **Python 读取 Parquet 并按客观标签筛选（需安装 `pyarrow`）**：
   ```bash
   python examples/load_with_pandas.py
   ```
3. **直接执行 SQL 查询片段**：
   ```bash
   sqlite3 demo/demo.sqlite3 < examples/sql_examples.sql
   ```
