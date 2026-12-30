<p align="center"><b>English</b> &nbsp;|&nbsp; <a href="README_zh.md">简体中文</a></p>

<div align="center">

# 印度建筑与文化风格数据集 | Indian Architectural & Cultural Style Image Dataset

### **29,730 Native >=2048px Photographs · 62.17 GiB · 5 Styles · 48 Metadata Fields**

High-resolution (>=2048px), open-licensed Indian architectural & cultural style photographs with 48 structured metadata fields and objective attribute tags.

[![Full Scale](https://img.shields.io/badge/Full%20Collection-29%2C730%20Images%20%C2%B7%2062.17%20GiB-0969DA)](DOCS.md)
[![Resolution](https://img.shields.io/badge/Resolution-Native%20%3E%3D2048px%20%28avg%203834x2821%29-1F883D)](#statistics--distribution)
[![Demo Included](https://img.shields.io/badge/This%20Repo-25--Image%20Demo-6E7781)](#dataset-tiers)
[![Code License](https://img.shields.io/badge/Code-MIT-lightgrey)](LICENSE)
[![Data License](https://img.shields.io/badge/Images-Multi--CC-orange)](DATA_LICENSE.md)
[![Sister Dataset](https://img.shields.io/badge/Sister%20Repo-British%20Style%20Dataset%20%2847%2C256%20Series%20Total%29-8250DF)](https://github.com/LinkWiseProject/british-style-image-dataset)

<table>
  <tr>
    <td align="center"><b>Full Collection Scale</b><br/><h3>29,730 Images</h3><sub>62.17 GiB unmodified JPEGs</sub></td>
    <td align="center"><b>Native Resolution</b><br/><h3>&gt;= 2048px</h3><sub>Avg 3834 &times; 2821 px</sub></td>
    <td align="center"><b>Structured Schema</b><br/><h3>5 Styles &middot; 48 Fields</h3><sub>Objective tags &amp; FTS5 index</sub></td>
    <td align="center"><b>Series Total (IN + UK)</b><br/><h3>47,256 Images</h3><sub>101.40 GiB across 2 repos</sub></td>
  </tr>
</table>

<sub><b>Scope Note:</b> This public GitHub repository hosts a lightweight <b>25-image showcase demo</b> and the complete schema/tooling; the full <b>29,730-image (62.17 GiB)</b> dataset is maintained separately (see <a href="#dataset-tiers">Dataset Tiers</a>).</sub>

<br/>

**[Visual Preview](#visual-preview)** · **[Dataset Tiers](#dataset-tiers)** · **[Statistics](#statistics--distribution)** · **[Repository Structure](#repository-structure)** · **[Quick Start](#quick-start)** · **[Schema](DOCS.md)** · **[Datasheet](DATASHEET.md)** · **[Changelog](CHANGELOG.md)**

</div>

---

## Visual Preview

Five primary architectural and cultural styles, 5 curated demo samples per style (25 samples included in `demo/`):

![Indian Architectural & Cultural Style Image Dataset Preview Grid](assets/preview_grid.jpg)

## Updates

- **`2026-12-30`**: Released **v1.0.0** GitHub Demo with full bilingual English / Simplified Chinese documentation, localized charts, 25 showcase samples, SQLite/Parquet/JSONL schema, and runnable examples.
- **Upcoming**: 500-image full-resolution Hugging Face Demo (unmodified >=2048px JPEG bytes in native Parquet shards) — *Coming Soon*.

## Highlights

- **Unmodified High-Resolution Photographs**: Every image in the full 29,730-image collection has short edge `>= 2048px` (average `3834 x 2821px`, total `62.17 GiB`). No AI upscaling, cropping, or watermark removal.
- **48 Structured Metadata Columns + Normalized Tags**: Covers style labels, visual evidence, English captions, framing/shot/angle/lighting/weather, color palette, props, model aesthetic & style-fit scores (3-5), perceptual hashes, GPS, and per-image CC attribution.
- **Objective Attribute Filtering**: Replaces opaque tier buckets with explicit fields and tags (`no_people`, `has_people`, `crowd_or_uncounted`, `face_detector_flagged`, `people_uncertain_identifiability`, `geo:source_record`, `geo:gps_in_country`, `geo:metadata_only`, `has_gps`).
- **Deduplicated & Traceable**: Exact SHA-256 and perceptual hash (`phash`/`dhash`) deduplication across the full corpus; every sample retains per-image Creative Commons attribution metadata.

## Dataset Tiers

| Tier | Images | Image Resolution | Metadata Included | Availability |
| :--- | ---: | :--- | :--- | :--- |
| **GitHub Demo (this repo)** | **25** (5 / style) | 1280px lightweight previews (~10 MiB total) | Matching 25-row SQLite, Parquet & JSONL | Direct `git clone` |
| **Hugging Face Demo** | **500** (100 / style) | Original unmodified >=2048px JPEG bytes (~1.1 GiB) | Matching 500-row native Parquet | Coming Soon |
| **Full Dataset** | **29,730** | Original unmodified >=2048px JPEG bytes (62.17 GiB) | Full SQLite (FTS5 + tags) & Parquet + sharded TAR | Contact via [GitHub Issues](https://github.com/LinkWiseProject/indian-style-image-dataset/issues) |

> Note: This repository intentionally distributes only the 25-sample demo metadata and does not expose full-dataset source URL dumps.

## Statistics & Distribution

![Full Dataset Statistics Overview](assets/stats_overview.png)

| Primary Style | Full Count | No People | Has People | Aesthetic >=4 | Has GPS | Volume (GiB) | Scope |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `Contemporary_Indian` | 2,429 | 1,250 | 1,179 | 426 | 1,203 | 4.49 | Modern Indian architecture, urban transit, residential/civic buildings, bridges, and contemporary interiors |
| `Dravidian` | 6,502 | 4,491 | 2,011 | 2,560 | 3,509 | 15.12 | South Indian temple architecture, gopurams, mandapas, vimanas, and carved stone iconography |
| `Mughal` | 6,413 | 3,381 | 3,032 | 3,083 | 2,249 | 11.16 | Indo-Islamic domes, pointed arches, red sandstone and white marble monuments, charbagh gardens |
| `Rajasthani` | 4,244 | 2,957 | 1,287 | 2,174 | 1,280 | 8.03 | Rajput forts, havelis, jharokha balconies, chhatris, stepwells, and painted courtyards |
| `Vernacular_Craft` | 10,142 | 9,147 | 995 | 2,819 | 5,158 | 23.38 | Regional traditional architecture, local craftwork, woodwork, textiles, and heritage details |

## Repository Structure

```text
indian-style-image-dataset/
├── README.md / README_zh.md           # Bilingual main documentation (EN / 简体中文)
├── DOCS.md / DOCS_zh.md               # Complete 48-column schema & tag dictionary (EN / 简体中文)
├── DATASHEET.md / DATASHEET_zh.md     # Datasheets for Datasets documentation (EN / 简体中文)
├── DATA_LICENSE.md / DATA_LICENSE_zh.md # Multi-CC license breakdown & compliance (EN / 简体中文)
├── CHANGELOG.md / CHANGELOG_zh.md     # Version history (EN / 简体中文)
├── LICENSE                            # MIT license (code & documentation only)
├── ATTRIBUTION.csv                    # Per-image author, license, and source URLs (25 samples)
├── schema.json / schema_zh.json       # Machine-readable column schemas (bilingual & Chinese)
├── assets/
│   ├── preview_grid.jpg / preview_grid_zh.jpg     # 5x5 showcase visual grid (EN / 简体中文)
│   └── stats_overview.png / stats_overview_zh.png # Full-dataset distribution chart (EN / 简体中文)
├── demo/
│   ├── images/<style>/*.jpg           # 25 lightweight 1280px preview photographs
│   ├── demo.sqlite3                   # 25-row SQLite DB (images, image_tags, images_fts, views)
│   ├── demo_metadata.parquet          # 25-row Apache Parquet metadata table
│   └── demo_metadata.jsonl            # 25-row JSONL metadata mirror
└── examples/
    ├── README.md / README_zh.md       # Usage instructions (EN / 简体中文)
    ├── query_demo.py                  # Standard-library SQLite CLI (summary, tags, FTS5 search)
    ├── load_with_pandas.py            # PyArrow Parquet loading & tag-filtering example
    └── sql_examples.sql               # Ready-to-run SQL query snippets
```

## Annotation Example

<details>
<summary>Click to expand a real metadata record from <code>demo/demo_metadata.jsonl</code></summary>

```json
{
  "image_uid": "india:123124186",
  "country": "india",
  "primary_style": "Contemporary_Indian",
  "secondary_styles": [
    "Vernacular_Craft"
  ],
  "width": 3840,
  "height": 2880,
  "orientation": "landscape",
  "has_people": false,
  "people_count": 0,
  "people_identifiable": "false",
  "face_detector_flagged": false,
  "scene": "interior",
  "shot": "wide",
  "angle": "eye_level",
  "light": "warm_artificial",
  "weather": "not_observable",
  "aesthetic": 5,
  "style_fit": 5,
  "geo_source": "source_record",
  "has_gps": true,
  "license": "CC BY-SA 4.0",
  "attribution": "Vinayaraj",
  "subject": "contemporary airport concourse with traditional regional mural painting and glass railing",
  "caption": "Modern airport interior featuring a curved wall adorned with a colorful traditional regional mural painting above a stairwell.",
  "style_evidence": [
    "contemporary public civic interior integrating a large-scale traditional Kerala mural painting into the architectural wall",
    "regional artistic narrative depicting classical dance, temple festivals, and coastal heritage in modern airport terminal"
  ],
  "colors": [
    "yellow",
    "white",
    "brown"
  ],
  "tags": [
    "no_people",
    "geo:source_record",
    "has_gps",
    "country:india",
    "style:Contemporary_Indian",
    "secondary_style:Vernacular_Craft",
    "scene:interior",
    "shot:wide",
    "angle:eye_level",
    "light:warm_artificial",
    "orient:landscape",
    "aesthetic:5",
    "style_fit:5",
    "color:yellow",
    "color:white",
    "color:brown",
    "license:CC BY-SA 4.0"
  ]
}
```

</details>

See [DOCS.md](DOCS.md) and [schema.json](schema.json) for the complete 48-column reference and all 10 objective tag groups.

## Quick Start

```bash
git clone https://github.com/LinkWiseProject/indian-style-image-dataset.git
cd indian-style-image-dataset

# 1. Inspect style summary in demo SQLite DB (Python stdlib only)
python examples/query_demo.py summary

# 2. List objective tags in the people or geo group
python examples/query_demo.py tags --group people

# 3. Filter strictly people-free, high-aesthetic samples
python examples/query_demo.py search --no-people --no-face-flag --min-aesthetic 4 --limit 10

# 4. Full-text search across captions, subjects, and visual evidence (SQLite FTS5)
python examples/query_demo.py search --fts "stone OR arch OR courtyard"

# 5. Load Parquet metadata with PyArrow
python examples/load_with_pandas.py
```

## Supported Tasks

- **Fine-Grained Style Classification**: 5 distinct regional architectural and cultural categories with visual evidence tags.
- **Style-Aligned Image Generation & LoRA Fine-Tuning**: Unmodified >=2048px originals paired with detailed framing, lighting, weather, and composition captions.
- **Vision-Language Model (VLM) Fine-Tuning**: 48-field structured scene, color, prop, and photography metadata per image.
- **Attribute-Constrained & Cross-Modal Retrieval**: Combine FTS5 text queries with `no_people`, `has_gps`, `shot:*`, `light:*`, and `aesthetic:*` filters.

## Licensing, Limitations & Ethics

- **Code & Documentation**: Licensed under [MIT](LICENSE).
- **Photographs & Annotations**: Distributed as a multi-license Creative Commons compilation; each photograph remains governed by its own CC license listed in [ATTRIBUTION.csv](ATTRIBUTION.csv) and [DATA_LICENSE.md](DATA_LICENSE.md).
- **AI Pre-Annotations**: Structured fields and captions were produced by vision-language models (Gemma 4 / Gemini) with automated quality screening rather than independent human expert review.
- **Portrait Screening**: Close-up identifiable portraits were excluded, and objective person/face-detector tags are retained for downstream filtering. See [DATASHEET.md](DATASHEET.md) for full details.

## Related Datasets

- **Sister Repository**: [LinkWiseProject/british-style-image-dataset](https://github.com/LinkWiseProject/british-style-image-dataset)

## Citation

If you reference this dataset schema or demo in research or engineering projects:

```bibtex
@misc{linkwiseproject2026indianstyle,
  title        = {Indian Architectural & Cultural Style Image Dataset},
  author       = {LinkWiseProject},
  year         = {2026},
  howpublished = {\url{https://github.com/LinkWiseProject/indian-style-image-dataset}}
}
```
