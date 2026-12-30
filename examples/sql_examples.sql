-- 1. Style summary
SELECT * FROM v_summary_by_style;

-- 2. Strictly people-free, face-unflagged, aesthetic >= 4
SELECT image_uid, primary_style, width, height, aesthetic, scene
FROM images
WHERE has_people = 0 AND face_detector_flagged = 0 AND aesthetic >= 4
ORDER BY aesthetic DESC, style_fit DESC
LIMIT 10;

-- 3. Tag-based filtering via normalized image_tags
SELECT i.image_uid, i.primary_style, i.geo_source, i.caption
FROM images i
JOIN image_tags t ON t.image_uid = i.image_uid
WHERE t.tag = 'has_people'
LIMIT 10;

-- 4. Full-text search via SQLite FTS5
SELECT i.image_uid, i.primary_style, i.subject
FROM images_fts f
JOIN images i ON i.image_uid = f.image_uid
WHERE images_fts MATCH 'stone OR arch OR courtyard'
LIMIT 10;
