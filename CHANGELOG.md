# Changelog

All notable changes to **Indian Architectural & Cultural Style Image Dataset** are documented in this file.

## [1.0.0] - 2026-12-30

### Added
- Initial public GitHub Demo release under `LinkWiseProject/indian-style-image-dataset` covering 5 primary styles (Contemporary_Indian, Dravidian, Mughal, Rajasthani, Vernacular_Craft).
- 25 curated 1280px demo preview images (5 per style: 4 people-free high-aesthetic + 1 distant-people/multi-geo tag showcase) and 5x5 overview grid (`assets/preview_grid.jpg`).
- Full-dataset statistical summary chart (`assets/stats_overview.png`) reflecting the 29,730-image (62.17 GiB) full collection.
- Matching 25-row SQLite database (with `image_tags` and FTS5 full-text search), Parquet snapshot, JSONL mirror, and runnable examples under `examples/`.
- Complete schema manual (`DOCS.md`), datasheet (`DATASHEET.md`), and multi-CC attribution documentation (`DATA_LICENSE.md`, `ATTRIBUTION.csv`).
