<p align="center"><b>English</b> &nbsp;|&nbsp; <a href="README_zh.md">简体中文</a></p>

# Usage Examples

← [Back to README](../README.md)

All scripts run out of the box against `demo/demo.sqlite3` or `demo/demo_metadata.parquet`, and work unchanged against the full dataset once acquired.

1. **CLI SQLite Query (standard library only)**:
   ```bash
   python examples/query_demo.py summary
   python examples/query_demo.py tags --group people
   python examples/query_demo.py search --no-people --min-aesthetic 4 --limit 10
   python examples/query_demo.py search --fts "stone OR dome OR brick"
   ```
2. **Python Parquet Filtering (`pyarrow`)**:
   ```bash
   python examples/load_with_pandas.py
   ```
3. **Direct SQLite Queries**:
   ```bash
   sqlite3 demo/demo.sqlite3 < examples/sql_examples.sql
   ```
