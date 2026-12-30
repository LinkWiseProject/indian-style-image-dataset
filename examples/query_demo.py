"""Standard-library CLI to inspect and query demo/demo.sqlite3 (compatible with full dataset.sqlite3)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sqlite3

DEFAULT_DB = Path(__file__).resolve().parent.parent / 'demo' / 'demo.sqlite3'


def main() -> None:
    ap = argparse.ArgumentParser(description='Query style image dataset SQLite database.')
    ap.add_argument('--db', default=str(DEFAULT_DB), help='Path to SQLite database')
    sub = ap.add_subparsers(dest='cmd', required=True)

    sub.add_parser('summary', help='Show per-style summary')

    p_tags = sub.add_parser('tags', help='List available objective tags and counts')
    p_tags.add_argument('--group', help='Filter by tag_group (people, geo, style, scene, photo, quality, color, license)')

    p_s = sub.add_parser('search', help='Filter images by style, tag, people, aesthetic, or full-text')
    p_s.add_argument('--style')
    p_s.add_argument('--tag', action='append')
    p_s.add_argument('--exclude-tag', action='append')
    p_s.add_argument('--no-people', action='store_true')
    p_s.add_argument('--no-face-flag', action='store_true')
    p_s.add_argument('--min-aesthetic', type=int)
    p_s.add_argument('--fts', help='SQLite FTS5 query across caption/subject/title/props')
    p_s.add_argument('--limit', type=int, default=10)
    args = ap.parse_args()

    con = sqlite3.connect(f'file:{Path(args.db).as_posix()}?mode=ro', uri=True)
    con.row_factory = sqlite3.Row

    if args.cmd == 'summary':
        total = con.execute('SELECT COUNT(*) FROM images').fetchone()[0]
        print(f'Total images in DB: {total}')
        for r in con.execute('SELECT * FROM v_summary_by_style'):
            print(dict(r))
        con.close()
        return

    if args.cmd == 'tags':
        sql = 'SELECT tag_group, tag, COUNT(*) AS cnt FROM image_tags'
        params = []
        if args.group:
            sql += ' WHERE tag_group = ?'
            params.append(args.group)
        sql += ' GROUP BY tag_group, tag ORDER BY tag_group, cnt DESC, tag'
        for r in con.execute(sql, params):
            print(f"{r['tag_group']:<16} {r['tag']:<34} {r['cnt']:>4}")
        con.close()
        return

    wheres, params = [], []
    if args.style:
        wheres.append('i.primary_style = ?'); params.append(args.style)
    if args.no_people:
        wheres.append('i.has_people = 0')
    if args.no_face_flag:
        wheres.append('i.face_detector_flagged = 0')
    if args.min_aesthetic is not None:
        wheres.append('i.aesthetic >= ?'); params.append(args.min_aesthetic)
    for t in args.tag or []:
        wheres.append('EXISTS (SELECT 1 FROM image_tags x WHERE x.image_uid=i.image_uid AND x.tag=?)'); params.append(t)
    for t in args.exclude_tag or []:
        wheres.append('NOT EXISTS (SELECT 1 FROM image_tags x WHERE x.image_uid=i.image_uid AND x.tag=?)'); params.append(t)
    if args.fts:
        wheres.append('i.image_uid IN (SELECT image_uid FROM images_fts WHERE images_fts MATCH ?)'); params.append(args.fts)

    clause = (' WHERE ' + ' AND '.join(wheres)) if wheres else ''
    cnt = con.execute(f'SELECT COUNT(*) FROM images i{clause}', params).fetchone()[0]
    rows = con.execute(
        f'SELECT image_uid, primary_style, width, height, aesthetic, has_people, geo_source, caption FROM images i{clause} LIMIT ?',
        params + [args.limit],
    ).fetchall()
    con.close()
    print(f'Matched: {cnt} (showing {len(rows)})')
    for r in rows:
        print(json.dumps(dict(r), ensure_ascii=False))


if __name__ == '__main__':
    main()
