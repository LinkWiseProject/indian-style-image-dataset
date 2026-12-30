# Schema & Tag Reference (`DOCS.md`)

This document describes the database tables, Parquet columns, and normalized objective tags used in **Indian Architectural & Cultural Style Image Dataset**. The 25-row GitHub demo (`demo/demo.sqlite3`, `demo/demo_metadata.parquet`, `demo/demo_metadata.jsonl`) shares the exact same schema as the full dataset.

## 1. Table & File Layout

- **`demo/demo.sqlite3`**: Self-contained SQLite database containing:
  - `images` — One row per photograph (48 columns).
  - `image_tags` — Normalized `(image_uid, tag_group, tag)` index table for fast set filtering.
  - `images_fts` — SQLite FTS5 virtual table indexing `subject`, `caption`, `source_title`, `composition`, `style_evidence`, and `props`.
  - `v_summary_by_style` — Per-style aggregate view.
  - `dataset_meta` — Schema version and build metadata.
- **`demo/demo_metadata.parquet`**: ZSTD-compressed Apache Parquet table aligned 1:1 with `images` (list columns stored natively as `list<string>`).
- **`demo/demo_metadata.jsonl`**: Line-delimited JSON mirror for quick inspection.

## 2. Column Reference (48 Fields)

### Identity & Style
| Column | Type | Description |
| :--- | :--- | :--- |
| `image_uid` | string | Primary key in `<country>:<candidate_id>` format |
| `country` | string | Dataset country identifier (`india` or `britain`) |
| `candidate_id` | string | Source catalog numeric/string ID |
| `primary_style` | string | Primary style label (5 classes) |
| `secondary_styles` | list\<string\> | Optional secondary architectural/cultural influences |
| `preview_path` / `image_path` | string | Relative JPEG path (`preview_path` in GitHub 1280px demo; `image_path` in full >=2048px release) |

### Technical & Deduplication
| Column | Type | Description |
| :--- | :--- | :--- |
| `width`, `height` | int32 | Original unmodified photograph dimensions in pixels (short edge >= 2048) |
| `aspect_ratio` | float64 | `width / height` |
| `orientation` | string | `landscape`, `portrait`, or `square` |
| `bytes` | int64 | Original JPEG file size in bytes |
| `sha256` | string | SHA-256 checksum of original unmodified JPEG bytes |
| `phash`, `dhash` | string | 64-bit perceptual and difference hash hex strings |

### People & Portrait Screening
| Column | Type | Description |
| :--- | :--- | :--- |
| `has_people` | bool | `true` if any person is visible in frame (`people_count != 0`) |
| `people_count` | int32 | `0` = none; positive integer = estimated visible count; `-1` = crowd / uncounted |
| `people_identifiable` | string | `false` or `uncertain` (close-up identifiable portraits are excluded) |
| `face_box_count` | int32 | Candidate boxes flagged by local face detector (may include carved statues or distant small figures) |
| `face_detector_flagged` | bool | `true` when `face_box_count > 0` |

### Visual Content & Photography
| Column | Type | Description |
| :--- | :--- | :--- |
| `scene` | string | Scene class (`building_exterior`, `interior`, `street`, `garden`, `rural`, `craft`, `object`, `textile`, `clothing_display`, `other`) |
| `subject` | string | Concise description of the main visual subject |
| `caption` | string | Detailed English photograph description |
| `clothing`, `action`, `state`, `effects` | string | Visible clothing, activity, physical state, and optical effects (`none` when absent) |
| `weather` | string | `sunny`, `overcast`, `rain`, `fog`, `snow`, or `not_observable` |
| `shot` | string | `wide`, `medium`, `close`, or `detail` |
| `angle` | string | `eye_level`, `low`, `high`, or `aerial` |
| `composition` | string | Framing and compositional summary |
| `light` | string | `daylight`, `diffuse_daylight`, `warm_artificial`, `mixed`, or `night` |
| `colors`, `props`, `style_evidence` | list\<string\> | Dominant color palette, notable props, and visual evidence supporting `primary_style` |
| `aesthetic`, `style_fit` | int32 | Vision-language model scores on a 3-5 scale |

### Geographic Verification, Licensing & Provenance
| Column | Type | Description |
| :--- | :--- | :--- |
| `geo_source` | string | Objective verification basis: `source_record`, `gps_in_country`, or `metadata_only` |
| `has_gps`, `gps_lat`, `gps_lon` | bool / float64 | Whether EXIF/source coordinates exist and their decimal latitude/longitude |
| `license`, `license_url` | string | Per-image Creative Commons short name and canonical license URL |
| `attribution` | string | Original photographer/author credit |
| `source_title`, `source_url` | string | Source repository file title and web page URL |
| `annotation_model`, `annotated_at` | string | Vision-language model name and timestamp |
| `tags` | list\<string\> | Flattened list of normalized objective tags |

## 3. Objective Tag Groups (`image_tags`)

Instead of opaque "strict/relaxed" bucket labels, users compose exact subsets via objective tags:

| Tag Group | Tag Values | Typical Filter Use |
| :--- | :--- | :--- |
| `people` | `no_people`, `has_people`, `crowd_or_uncounted`, `face_detector_flagged`, `people_uncertain_identifiability` | Exclude crowds or face-flagged frames |
| `geo` | `has_gps`, `geo:source_record`, `geo:gps_in_country`, `geo:metadata_only` | Require verified coordinates or archive location |
| `style` | `style:<primary_style>` and `secondary_style:<style>` | Single-style LoRA or multi-label retrieval |
| `scene` | `scene:building_exterior`, `scene:interior`, `scene:street`, `scene:garden`, `scene:rural`, `scene:craft`, ... | Separate exteriors, interiors, and craft details |
| `photo` | `shot:*`, `angle:*`, `light:*`, `weather:*`, `orient:*` | Control framing, lighting, and aspect orientation |
| `quality` | `aesthetic:3/4/5`, `style_fit:3/4/5` | Threshold visual quality for training |
| `color` | `color:<name>` | Color-palette retrieval |
| `license` | `license:<CC short name>` | Restrict downstream use to CC0 / CC BY only |
