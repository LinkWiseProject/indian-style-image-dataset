<p align="center"><a href="DATASHEET.md">English</a> &nbsp;|&nbsp; <b>简体中文</b></p>

# 印度建筑与文化风格高清图像数据集 — 数据集说明书（`DATASHEET_zh.md`）

← [返回中文首页](README_zh.md)

参照 *Datasheets for Datasets*（Gebru 等，2021）规范编写。

## 一、构建目的
- **用途**：面向细粒度建筑与文化风格分类、风格文生图与 LoRA 微调、多模态大模型指令微调以及跨模态检索，提供全量短边 ≥2048 像素、开放许可且带 48 列结构化标注的高清印度风格摄影数据集。
- **维护方**：`LinkWiseProject`（2026）。

## 二、数据构成
- **全量规模**：共 29,730 张照片（逻辑体积 62.17 GiB），覆盖 5 类主风格：当代印度（`Contemporary_Indian`）、达罗毗荼（`Dravidian`）、莫卧儿（`Mughal`）、拉贾斯坦（`Rajasthani`）、乡土民居与工艺（`Vernacular_Craft`）。
- **GitHub 公开样例**：精选 25 张 1280px 预览图（每类 5 张）及对应的 25 行 SQLite、Parquet 与 JSONL 元数据；本仓不公开全量源图链接清单。
- **分辨率特征**：全量最小短边 2048 像素，平均分辨率 3834 × 2821 像素，最大长边 10892 像素。
- **人物与地理构成（全量）**：
  - 画面无人（`no_people`）：21,226 张（71.4%）；画面有人（`has_people`）：8,504 张（28.6%）；人脸检测框提示（`face_detector_flagged`）：2,892 张。
  - 来源档案核实（`geo:source_record`）：13,133 张；GPS 境内核实（`geo:gps_in_country`）：7,971 张；元数据排外保留（`geo:metadata_only`）：8,626 张。
- **训练/评测划分**：当前未预设固定 `train/val/test` 切分；下游建评测集时建议按摄影师（`attribution`）与地理位置/GPS 聚合分组，防止同一地标跨集泄漏。

## 三、采集、筛选与标注流程
- **图像来源**：公开开放许可摄影平台（以 Wikimedia Commons 为主），原样保留 JPEG 文件，不做超分放大、裁剪、去水印或生成式修图。
- **去重机制**：全库执行 SHA-256 精确去重与多索引感知哈希近重复去重（`phash` 汉明距离 ≤ 4、`dhash` ≤ 8 且宽高比差异 < 4%）。
- **视觉标注流水线**：由视觉大模型（Gemma 4 / Gemini）看图生成结构化视觉字段、英文描述、审美分（3–5）与风格契合分（3–5），视觉推理阶段不向模型输入原始文件名或检索词，同时叠加本地人脸框自动筛查。
- **已知局限**：
  - 全部标签与描述属于 **AI 预标注**，未经独立人工专家逐图金标终审。
  - 全量 5 类风格数量存在自然不均衡，训练时建议按需做均衡采样或类别加权。

## 四、法律、许可与隐私边界
- **多许可汇编**：全量照片携带多种知识共享许可（CC BY-SA：21,556 张、CC BY：6,784 张、CC0：1,390 张），使用或再分发时须逐图遵循各自的 `license`、`license_url`、`attribution` 与 `source_url` 字段。
- **人物与肖像**：已剔除近景可识别真人肖像；远景或偶发路人保留 `has_people`、`people_identifiable` 与 `face_detector_flagged` 标记，可通过 `WHERE has_people = 0 AND face_detector_flagged = 0` 一键过滤。公开知识共享许可不构成签署的肖像或物权授权。

## 五、分发与维护
- **GitHub 轻仓库**：`https://github.com/LinkWiseProject/indian-style-image-dataset`
- **Hugging Face 500 张原图 Demo**：规划中（即将上线）。
- **完整版获取与下架反馈**：请通过 `https://github.com/LinkWiseProject/indian-style-image-dataset/issues` 提交联系。
