<p align="center"><a href="DOCS.md">English</a> &nbsp;|&nbsp; <b>简体中文</b></p>

# 字段手册与客观标签字典（`DOCS_zh.md`）

← [返回中文首页](README_zh.md) · [纯中文结构定义（`schema_zh.json`）](schema_zh.json)

本手册说明 **印度建筑与文化风格高清图像数据集** 的全部表结构、48 列元数据字段、核心枚举值中英对照以及 10 组客观属性标签。GitHub 25 行样例库与完整数据集结构 100% 一致。

> **关于英文键名的说明**：SQLite、Parquet 与 JSONL 文件底层保留统一英文列名和枚举键，以便 SQL 查询和 Python 训练脚本跨语言直接复用；所有字段中文名称、说明与枚举含义均在本页与 `schema_zh.json` 中提供完整对照。

## 一、核心存储文件

- **`demo/demo.sqlite3`**：自包含 SQLite 数据库，内含：
  - `images`：图片主表，每图一行，共 48 列。
  - `image_tags`：归一化标签表 `(image_uid, tag_group, tag)`，用于毫秒级组合筛选。
  - `images_fts`：FTS5 全文检索虚拟表，索引 `subject`、`caption`、`source_title`、`composition`、`style_evidence` 与 `props`。
  - `v_summary_by_style`：按风格聚合的统计视图。
  - `dataset_meta`：版本与构建元信息表。
- **`demo/demo_metadata.parquet`**：ZSTD 压缩的 Apache Parquet 列式表，与 `images` 主表 1:1 对齐。
- **`demo/demo_metadata.jsonl`**：按行存储的 JSONL 元数据副本，便于直接阅读。

## 二、48 列字段全表（中英对照）

### 1. 身份与风格字段
| 中文名称 | 原始字段键名 | 数据类型 | 字段说明 |
| :--- | :--- | :--- | :--- |
| 图像唯一标识 | `image_uid` | `string` | 全局唯一主键，格式为 <country>:<candidate_id> |
| 国家标识 | `country` | `string` | 所属国家子集（india 或 britain） |
| 原始候选编号 | `candidate_id` | `string` | 原始采集编目编号 |
| 主风格 | `primary_style` | `string` | 主建筑或文化风格标签（5 类） |
| 次风格列表 | `secondary_styles` | `list<string>` | 可选的次要风格影响列表 |
| 预览图相对路径 | `preview_path` | `string` | 图像相对路径（GitHub 轻仓库为 1280px 预览路径，完整版为 ≥2048px 原图路径） |

### 2. 技术规格与去重字段
| 中文名称 | 原始字段键名 | 数据类型 | 字段说明 |
| :--- | :--- | :--- | :--- |
| 原图宽度 | `width` | `int32` | 原始未缩放图像宽度（像素） |
| 原图高度 | `height` | `int32` | 原始未缩放图像高度（像素） |
| 宽高比 | `aspect_ratio` | `float64` | 原图宽高比（width / height） |
| 画幅方向 | `orientation` | `string` | 画幅方向：landscape（横幅）、portrait（竖幅）、square（方幅） |
| 原图字节大小 | `bytes` | `int64` | 原始 JPEG 文件字节数 |
| SHA-256 校验值 | `sha256` | `string` | 原始 JPEG 文件的 SHA-256 摘要，用于精确去重与完整性校验 |
| 感知哈希 | `phash` | `string` | 64 位十六进制感知哈希，用于近重复检索 |
| 差异哈希 | `dhash` | `string` | 64 位十六进制差异哈希，辅助近重复筛查 |

### 3. 人物与肖像筛查字段
| 中文名称 | 原始字段键名 | 数据类型 | 字段说明 |
| :--- | :--- | :--- | :--- |
| 画面是否有人 | `has_people` | `bool` | 画面中是否可见人物（people_count 不为 0 时为 true） |
| 可见人数 | `people_count` | `int32` | 画面可见人数：0 为无人，正整数为估算人数，-1 为人群或无法逐一计数 |
| 人物可辨认性 | `people_identifiable` | `string` | 人物面部可辨认状态：false（不可辨认/无人）或 uncertain（远景/背影不确定）；近景清晰肖像已剔除 |
| 人脸检测框数 | `face_box_count` | `int32` | 本地人脸检测器检出的候选框数量（可能包含雕塑、壁画或远景小人） |
| 是否触发人脸框提示 | `face_detector_flagged` | `bool` | face_box_count 大于 0 时为 true，便于下游按需严格过滤 |

### 4. 画面内容与摄影参数字段
| 中文名称 | 原始字段键名 | 数据类型 | 字段说明 |
| :--- | :--- | :--- | :--- |
| 场景类型 | `scene` | `string` | 画面场景类别（建筑外观、室内、街景、花园、乡村、工艺等） |
| 画面主体 | `subject` | `string` | 画面主体简明描述（英文） |
| 详细画面描述 | `caption` | `string` | 模型生成的详细英文图文描述 |
| 服饰信息 | `clothing` | `string` | 可见服饰说明，无则为 none |
| 天气状况 | `weather` | `string` | 天气状况：晴、阴、雨、雾、雪或室内不可观测 |
| 动作行为 | `action` | `string` | 画面中可见动作行为，无则为 none |
| 物体/建筑状态 | `state` | `string` | 主体物理或视觉状态说明 |
| 景别 | `shot` | `string` | 拍摄景别：全景、中景、近景或细部特写 |
| 机位角度 | `angle` | `string` | 拍摄机位：平视、仰拍、俯拍或航拍 |
| 构图描述 | `composition` | `string` | 构图方式与视觉结构描述（英文） |
| 光照条件 | `light` | `string` | 光照类型：自然日光、漫射日光、暖色人工光、混合光或夜间 |
| 镜头与光学效果 | `effects` | `string` | 可见光学或镜头效果，无则为 none |
| 主色调列表 | `colors` | `list<string>` | 画面主色调词汇列表 |
| 画面元素/道具 | `props` | `list<string>` | 画面中次要可见物体与元素列表 |
| 风格判定视觉依据 | `style_evidence` | `list<string>` | 支持主风格归类的具体视觉特征依据列表 |
| 审美评分 | `aesthetic` | `int32` | 视觉模型审美预评分（3 至 5 分） |
| 风格契合度评分 | `style_fit` | `int32` | 视觉模型风格契合度预评分（3 至 5 分） |

### 5. 地理核验、许可与溯源字段
| 中文名称 | 原始字段键名 | 数据类型 | 字段说明 |
| :--- | :--- | :--- | :--- |
| 地理核验来源 | `geo_source` | `string` | 拍摄地核验客观依据：来源档案核实、GPS 坐标境内核实、元数据排外保留 |
| 是否带 GPS 坐标 | `has_gps` | `bool` | 照片来源或 EXIF 中是否附带经纬度坐标 |
| 纬度 | `gps_lat` | `float64` | 十进制度纬度（无坐标时为空） |
| 经度 | `gps_lon` | `float64` | 十进制度经度（无坐标时为空） |
| 开源许可简称 | `license` | `string` | 单图对应的知识共享许可简称（如 CC BY-SA 4.0、CC0） |
| 许可协议链接 | `license_url` | `string` | 单图对应许可协议的官方链接 |
| 作者署名 | `attribution` | `string` | 原始摄影师或创作者署名 |
| 来源文件标题 | `source_title` | `string` | 来源平台的原始文件标题 |
| 来源页面链接 | `source_url` | `string` | 来源平台的原始网页链接 |
| 预标注模型 | `annotation_model` | `string` | 生成结构化标注的视觉大模型名称 |
| 标注时间 | `annotated_at` | `string` | 完成视觉预标注的时间戳 |
| 客观属性标签列表 | `tags` | `list<string>` | 归一化客观属性标签列表，用于多维度组合筛选 |

## 三、核心枚举值中英对照

### 主风格（`primary_style`）
| 原始枚举键 | 中文名称 | 风格范围说明 |
| :--- | :--- | :--- |
| `Contemporary_Indian` | 当代印度 | 当代印度建筑、城市交通枢纽、现代住宅、桥梁与室内空间 |
| `Dravidian` | 达罗毗荼 | 南印度达罗毗荼神庙建筑、高塔门楼与石雕细部 |
| `Mughal` | 莫卧儿 | 莫卧儿时期穹顶、尖拱、红砂岩与白大理石建筑及园林 |
| `Rajasthani` | 拉贾斯坦 | 拉贾斯坦堡垒、哈维利宅邸、镂空窗廊与阶梯井 |
| `Vernacular_Craft` | 乡土民居与工艺 | 印度地方民居传统营造、木石工艺与手工艺细部 |

### 常用属性枚举对照
| 字段 | 原始枚举键与中文含义 |
| :--- | :--- |
| 场景类型（`scene`） | `building_exterior` 建筑外观 · `interior` 室内空间 · `street` 街景 · `garden` 花园/园林 · `rural` 乡村风貌 · `craft` 工艺/雕刻 · `object` 独立器物 · `textile` 织物纹样 · `clothing_display` 服饰陈列 · `other` 其他 |
| 景别（`shot`） | `wide` 全景/远景 · `medium` 中景 · `close` 近景 · `detail` 细节特写 |
| 机位角度（`angle`） | `eye_level` 平视 · `low` 低机位仰拍 · `high` 高机位俯拍 · `aerial` 航拍 |
| 光照条件（`light`） | `daylight` 自然日光 · `diffuse_daylight` 漫射日光 · `warm_artificial` 暖色人工光 · `mixed` 混合光 · `night` 夜间 |
| 天气状况（`weather`） | `sunny` 晴天 · `overcast` 阴天 · `rain` 雨天 · `fog` 雾天 · `snow` 雪天 · `not_observable` 不可观测（如室内） |
| 画幅方向（`orientation`） | `landscape` 横幅 · `portrait` 竖幅 · `square` 方幅 |
| 人物可辨认性（`people_identifiable`） | `false` 无可辨认人物 · `uncertain` 远景或背影不确定（近景清晰肖像全库已排除） |
| 地理核验来源（`geo_source`） | `source_record` 来源档案已核实拍摄地 · `gps_in_country` GPS 坐标落在本国境内 · `metadata_only` 无 GPS 经元数据排外保留 |

## 四、10 组客观属性标签（`image_tags`）

| 标签组（`tag_group`） | 典型标签键名 | 中文含义与典型筛选用途 |
| :--- | :--- | :--- |
| `people`（人物） | `no_people`、`has_people`、`crowd_or_uncounted`、`face_detector_flagged`、`people_uncertain_identifiability` | 画面无人 / 画面有人 / 人群 / 人脸框提示 / 远景不确定人物，用于一键筛除含人图 |
| `geo`（地理） | `has_gps`、`geo:source_record`、`geo:gps_in_country`、`geo:metadata_only` | 按 GPS 坐标有无或地理核验严格程度切片 |
| `country`（国家） | `country:india`、`country:britain` | 跨国合并使用时按国家筛选 |
| `style` / `secondary_style`（风格） | `style:<主风格>`、`secondary_style:<次风格>` | 单风格 LoRA 训练或多标签检索 |
| `scene`（场景） | `scene:building_exterior`、`scene:interior`、`scene:street`、`scene:garden` 等 | 区分建筑外观、室内空间、街景与工艺细节 |
| `photo`（摄影参数） | `shot:*`、`angle:*`、`light:*`、`weather:*`、`orient:*` | 按景别、机位、光照、天气与横竖画幅筛选 |
| `quality`（质量分） | `aesthetic:3/4/5`、`style_fit:3/4/5` | 按模型审美分或风格契合分设定训练阈值 |
| `color`（主色调） | `color:<颜色英文词>` | 按画面主色调做色彩检索 |
| `license`（许可） | `license:<CC 协议简称>` | 按需限定仅使用 `CC0` 或 `CC BY` 子集 |
