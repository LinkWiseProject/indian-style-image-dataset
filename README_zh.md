# 印度建筑与文化风格高清图像数据集

[English README](README.md) · [字段手册](DOCS.md) · [数据集说明书](DATASHEET.md) · [许可说明](DATA_LICENSE.md) · [姊妹仓库：british-style-image-dataset](https://github.com/LinkWiseProject/british-style-image-dataset)

全量短边 ≥2048 像素、开放许可的印度建筑与文化风格高清图像数据集，配备 48 列结构化标注与客观属性标签。

本仓库为 `LinkWiseProject` 发布的 **25 张轻量展示 Demo**（5 类风格 × 5 张，1280px 预览图，整仓 < 10 MiB），附完整 48 列字段规范、样例 SQLite/Parquet 数据库与可运行示例脚本，不含全量原图链接。

## 视觉预览（5 风格 × 5 样本）

![样本视觉预览](assets/preview_grid.jpg)

## 发布层级对比

| 层级 | 样本数 | 图像规格 | 元数据范围 | 获取方式 |
| :--- | ---: | :--- | :--- | :--- |
| **GitHub 轻仓库（本仓）** | **25 张**（每类 5 张） | 1280px 预览图（< 10 MiB） | 对应 25 行 SQLite / Parquet / JSONL | 直接 `git clone` |
| **Hugging Face Demo** | **500 张**（每类 100 张） | 未缩放 ≥2048px 原图 Parquet（约 1.1 GiB） | 对应 500 行内嵌原图 Parquet | 即将上线 |
| **完整数据集** | **29,730 张** | 未缩放 ≥2048px 原图（62.17 GiB） | 全量 SQLite（含 FTS5 与标签表）+ Parquet + 分卷 TAR | 通过 [GitHub Issues](https://github.com/LinkWiseProject/indian-style-image-dataset/issues) 联系 |

## 全量数据集统计与风格分布

![全量数据集统计总览](assets/stats_overview.png)

| 主风格 | 全量张数 | 画面无人 | 画面有人 | 审美 ≥4 | 带 GPS | 体积 (GiB) | 覆盖内容 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `Contemporary_Indian` | 2,429 | 1,250 | 1,179 | 426 | 1,203 | 4.49 | 当代印度建筑、城市交通枢纽、现代住宅、桥梁与室内空间 |
| `Dravidian` | 6,502 | 4,491 | 2,011 | 2,560 | 3,509 | 15.12 | 南印度达罗毗荼神庙建筑、高塔门楼与石雕细部 |
| `Mughal` | 6,413 | 3,381 | 3,032 | 3,083 | 2,249 | 11.16 | 莫卧儿时期穹顶、尖拱、红砂岩与白大理石建筑及园林 |
| `Rajasthani` | 4,244 | 2,957 | 1,287 | 2,174 | 1,280 | 8.03 | 拉贾斯坦堡垒、哈维利宅邸、镂空窗廊与阶梯井 |
| `Vernacular_Craft` | 10,142 | 9,147 | 995 | 2,819 | 5,158 | 23.38 | 印度地方民居传统营造、木石工艺与手工艺细部 |

## 快速上手

```bash
git clone https://github.com/LinkWiseProject/indian-style-image-dataset.git
cd indian-style-image-dataset

python examples/query_demo.py summary
python examples/query_demo.py tags --group people
python examples/query_demo.py search --no-people --no-face-flag --min-aesthetic 4 --limit 10
python examples/load_with_pandas.py
```

## 许可与边界说明

- **代码与文档**：MIT 协议（见 [LICENSE](LICENSE)）。
- **图片与标注**：图片为多许可知识共享协议混合汇编，逐图遵循 [ATTRIBUTION.csv](ATTRIBUTION.csv) 与 [DATA_LICENSE.md](DATA_LICENSE.md) 中的原图许可和署名义务。
- **AI 预标注声明**：48 列标注与英文描述由视觉大模型预标注加自动质检生成，未经独立人工逐图金标终审；全库已过滤近景可识别人脸并保留 `has_people`、`face_detector_flagged` 等客观标签供下游自主筛选，但公开许可不构成签署的肖像或物权授权。
