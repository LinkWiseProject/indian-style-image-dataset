<p align="center"><b>English</b> &nbsp;|&nbsp; <a href="DOCS_zh.md">简体中文</a></p>

# Schema & Tag Reference (`DOCS.md`)

← [Back to README](README.md) · [Machine-Readable Schema (`schema.json`)](schema.json)

This document defines the database tables, 48 metadata columns, and 10 objective tag groups used in **Indian Architectural & Cultural Style Image Dataset**. The 25-row GitHub demo shares the exact same schema as the full dataset.

## 1. Storage Files

- **`demo/demo.sqlite3`**: Self-contained SQLite database containing:
  - `images` — One row per photograph (48 columns).
  - `image_tags` — Normalized `(image_uid, tag_group, tag)` index table for fast multi-tag filtering.
  - `images_fts` — SQLite FTS5 full-text index across `subject`, `caption`, `source_title`, `composition`, `style_evidence`, and `props`.
  - `v_summary_by_style` — Per-style aggregate view.
  - `dataset_meta` — Schema version and build metadata.
- **`demo/demo_metadata.parquet`**: ZSTD-compressed Apache Parquet table aligned 1:1 with `images`.
- **`demo/demo_metadata.jsonl`**: Line-delimited JSON mirror.

## 2. Column Reference (48 Fields)

### Identity & Style
| Column | Type | Description |
| :--- | :--- | :--- |
| `image_uid` | `string` | Unique identifier (<country>:<candidate_id>) |
| `country` | `string` | Country subset (india or britain) |
| `candidate_id` | `string` | Source catalog identifier |
| `primary_style` | `string` | Primary architectural/cultural style label |
| `secondary_styles` | `list<string>` | Optional secondary style influences |
| `preview_path` | `string` | Relative JPEG path (preview_path in 1280px GitHub demo; image_path in >=2048px full release) |

### Technical & Deduplication
| Column | Type | Description |
| :--- | :--- | :--- |
| `width` | `int32` | Original image width in pixels |
| `height` | `int32` | Original image height in pixels |
| `aspect_ratio` | `float64` | width / height |
| `orientation` | `string` | landscape, portrait, or square |
| `bytes` | `int64` | Original JPEG byte size |
| `sha256` | `string` | SHA-256 hash of original JPEG bytes |
| `phash` | `string` | 64-bit perceptual hash hex |
| `dhash` | `string` | 64-bit difference hash hex |

### People & Portrait Screening
| Column | Type | Description |
| :--- | :--- | :--- |
| `has_people` | `bool` | Whether any person is visible in frame (True if people_count != 0) |
| `people_count` | `int32` | 0 = none, >0 = visible count, -1 = crowd/uncounted |
| `people_identifiable` | `string` | false or uncertain (close-up identifiable portraits excluded) |
| `face_box_count` | `int32` | Face detector candidate box count (may include statues or distant small figures) |
| `face_detector_flagged` | `bool` | True when face_box_count > 0 |

### Visual Content & Photography
| Column | Type | Description |
| :--- | :--- | :--- |
| `scene` | `string` | Scene category (building_exterior, interior, street, garden, rural, craft, etc.) |
| `subject` | `string` | Concise main subject description |
| `caption` | `string` | Detailed English visual caption |
| `clothing` | `string` | Visible clothing note or none |
| `weather` | `string` | sunny, overcast, rain, fog, snow, or not_observable |
| `action` | `string` | Visible activity or none |
| `state` | `string` | Physical/visual condition of subject |
| `shot` | `string` | wide, medium, close, or detail |
| `angle` | `string` | eye_level, low, high, or aerial |
| `composition` | `string` | Visual framing and composition description |
| `light` | `string` | daylight, diffuse_daylight, warm_artificial, mixed, or night |
| `effects` | `string` | Optical/lens effects or none |
| `colors` | `list<string>` | Dominant color palette terms |
| `props` | `list<string>` | Notable secondary objects/elements |
| `style_evidence` | `list<string>` | Visual evidence supporting primary_style |
| `aesthetic` | `int32` | Model aesthetic score (3-5) |
| `style_fit` | `int32` | Model style-fit score (3-5) |

### Geographic Verification, Licensing & Provenance
| Column | Type | Description |
| :--- | :--- | :--- |
| `geo_source` | `string` | Geographic verification basis: source_record, gps_in_country, or metadata_only |
| `has_gps` | `bool` | Whether EXIF/source GPS coordinates exist |
| `gps_lat` | `float64` | Latitude (nullable) |
| `gps_lon` | `float64` | Longitude (nullable) |
| `license` | `string` | Per-image Creative Commons license short name |
| `license_url` | `string` | Per-image license URL |
| `attribution` | `string` | Original photographer/author credit |
| `source_title` | `string` | Source file title |
| `source_url` | `string` | Source web page URL |
| `annotation_model` | `string` | Vision-language model that produced the annotation |
| `annotated_at` | `string` | Annotation timestamp |
| `tags` | `list<string>` | Normalized objective attribute tags (e.g., no_people, has_people, has_gps, scene:*, shot:*) |

## 3. Objective Tag Groups (`image_tags`)

| Tag Group | Tag Values | Typical Filter Use |
| :--- | :--- | :--- |
| `people` | `no_people`, `has_people`, `crowd_or_uncounted`, `face_detector_flagged`, `people_uncertain_identifiability` | Exclude crowds or face-flagged frames |
| `geo` | `has_gps`, `geo:source_record`, `geo:gps_in_country`, `geo:metadata_only` | Require verified coordinates or archive location |
| `country` | `country:india`, `country:britain` | Cross-country selection |
| `style` / `secondary_style` | `style:<primary_style>`, `secondary_style:<style>` | Single-style LoRA or multi-label retrieval |
| `scene` | `scene:building_exterior`, `scene:interior`, `scene:street`, `scene:garden`, `scene:rural`, `scene:craft`, ... | Separate exteriors, interiors, and details |
| `photo` | `shot:*`, `angle:*`, `light:*`, `weather:*`, `orient:*` | Control framing, lighting, and orientation |
| `quality` | `aesthetic:3/4/5`, `style_fit:3/4/5` | Threshold visual quality for training |
| `color` | `color:<name>` | Color-palette retrieval |
| `license` | `license:<CC short name>` | Restrict downstream use to CC0 / CC BY only |
