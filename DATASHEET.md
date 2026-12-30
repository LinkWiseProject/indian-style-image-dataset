<p align="center"><b>English</b> &nbsp;|&nbsp; <a href="DATASHEET_zh.md">简体中文</a></p>

# Datasheet for Indian Architectural & Cultural Style Image Dataset

← [Back to README](README.md)

Following *Datasheets for Datasets* (Gebru et al., 2021).

## 1. Motivation
- **Purpose**: Provide high-resolution (>=2048px short edge), open-licensed, richly annotated India architectural and cultural style imagery for fine-grained classification, style-conditioned image generation, vision-language fine-tuning, and cross-modal retrieval.
- **Maintainer**: `LinkWiseProject` (2026).

## 2. Composition
- **Full Dataset Volume**: 29,730 photographs (62.17 GiB), spanning 5 primary styles (Contemporary_Indian, Dravidian, Mughal, Rajasthani, Vernacular_Craft).
- **Public GitHub Demo**: 25 curated preview photographs (5 per style, 1280px max edge) paired with their matching 25-row SQLite, Parquet, and JSONL metadata. Full-dataset source URLs are not distributed in this demo repository.
- **Resolution**: Minimum short edge 2048px; average 3834 x 2821px; maximum long edge 10892px.
- **People & Geographic Breakdown (Full Dataset)**:
  - `no_people`: 21,226 (71.4%); `has_people`: 8,504 (28.6%); `face_detector_flagged`: 2,892.
  - `geo:source_record`: 13,133; `geo:gps_in_country`: 7,971; `geo:metadata_only`: 8,626.
- **Splits**: No canonical train/val/test split is pre-assigned yet. Downstream benchmarks should group by author (`attribution`) and location/GPS to prevent site leakage across splits.

## 3. Collection, Screening & Annotation
- **Sources**: Publicly accessible open-licensed photographs (primarily Wikimedia Commons). Original JPEG files are retained without upscaling, cropping, watermark removal, or synthetic edits.
- **Deduplication**: Exact SHA-256 deduplication plus multi-index perceptual deduplication (`phash` Hamming distance <= 4, `dhash` <= 8, aspect ratio difference < 4%).
- **Annotation Pipeline**: Vision-language models (Gemma 4 / Gemini) generated structured visual fields, captions, aesthetic scores (3-5), and style-fit scores (3-5) without passing source filenames or queries into the visual prompt, combined with automated local face-box screening.
- **Known Limitations**:
  - Annotations are **AI pre-annotations**, not independent human-expert ground truth.
  - Class counts in the full dataset are imbalanced across the 5 styles; users should apply balanced sampling or class weights as needed.

## 4. Legal, Licensing & Privacy
- **Multi-License Compilation**: Full dataset images carry Creative Commons licenses (CC BY-SA: 21,556, CC BY: 6,784, CC0: 1,390). Each image must follow its own `license`, `license_url`, `attribution`, and `source_url` fields.
- **Portraits**: Close-up identifiable portraits (`identifiable_people = true`) were filtered out. Distant/incidental passersby remain tagged via `has_people`, `people_identifiable`, and `face_detector_flagged` so users can exclude them cleanly (`WHERE has_people = 0 AND face_detector_flagged = 0`). Public CC licenses do not constitute signed model or property releases.

## 5. Distribution & Maintenance
- **GitHub Demo Repository**: `https://github.com/LinkWiseProject/indian-style-image-dataset`
- **Hugging Face Full-Res Demo (500 images)**: Planned (Coming Soon).
- **Full Dataset Access & Takedown Requests**: Contact via GitHub Issues on `https://github.com/LinkWiseProject/indian-style-image-dataset`.
