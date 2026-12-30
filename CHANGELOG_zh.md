<p align="center"><a href="CHANGELOG.md">English</a> &nbsp;|&nbsp; <b>简体中文</b></p>

# 更新日志（`CHANGELOG_zh.md`）

← [返回中文首页](README_zh.md)

本文档记录 **印度建筑与文化风格高清图像数据集** 的主要版本变更。

## [1.0.1] - 2026-12-30

### 新增
- 在仓库全部 Markdown 文档最顶部加入居中显眼的中英文切换条（`English | 简体中文`）。
- 补齐 1:1 镜像全套中文文档：`README_zh.md`、`DOCS_zh.md`（含 48 列字段中英对照与枚举字典）、`DATASHEET_zh.md`、`DATA_LICENSE_zh.md`、`CHANGELOG_zh.md` 与 `examples/README_zh.md`。
- 升级 `schema.json` 补充中文字段名称与说明，新增纯中文对照文件 `schema_zh.json`，并生成中文版 5×5 拼图（`assets/preview_grid_zh.jpg`）和全量统计图（`assets/stats_overview_zh.png`）。

## [1.0.0] - 2026-12-30

### 新增
- 在 `LinkWiseProject/indian-style-image-dataset` 发布初始 GitHub Demo 仓库，覆盖 5 类主风格（当代印度（`Contemporary_Indian`）、达罗毗荼（`Dravidian`）、莫卧儿（`Mughal`）、拉贾斯坦（`Rajasthani`）、乡土民居与工艺（`Vernacular_Craft`））。
- 提供 25 张精选 1280px 样图（每类 5 张）、5×5 视觉预览拼图，以及反映全量 29,730 张（62.17 GiB）数据分布的统计总览图。
- 提供对应 25 行 SQLite 数据库（含归一化标签表与 FTS5 全文检索）、Parquet、JSONL 与 `examples/` 可运行查询脚本。
