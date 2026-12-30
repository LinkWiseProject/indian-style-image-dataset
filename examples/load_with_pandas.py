"""Read demo/demo_metadata.parquet with PyArrow and filter by objective tags."""
from pathlib import Path
import pyarrow.parquet as pq

pq_path = Path(__file__).resolve().parent.parent / 'demo' / 'demo_metadata.parquet'
rows = pq.read_table(pq_path).to_pylist()

clean_high_aes = [
    r for r in rows
    if not r['has_people'] and not r['face_detector_flagged'] and r['aesthetic'] >= 4
]
print(f"Loaded {len(rows)} demo rows | people-free & aesthetic>=4: {len(clean_high_aes)}")
for r in clean_high_aes[:5]:
    print(f"  {r['image_uid']} | {r['primary_style']} | {r['width']}x{r['height']} | tags={r['tags'][:5]}")
