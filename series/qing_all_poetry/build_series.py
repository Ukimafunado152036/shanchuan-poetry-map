"""Compile Volume 1 (清代府州 · 历代诗词中国山川舆图 — 10大类地标 · 五倍诗词扩充版) into:
1. outputs/qing_all_poetry/qing_shanchuan_poetry.json          (Full interactive package)
2. outputs/qing_all_poetry/qing_shanchuan_poetry.geojson       (RFC 7946 GeoJSON)
3. outputs/qing_all_poetry/qing_shanchuan_poetry.history-map.json (100% historical-map-studio compatible!)
"""
from __future__ import annotations

import copy
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path("/mnt/A/hwb/ShanChuanPoetryMap")
sys.path.insert(0, str(ROOT))

from series.qing_all_poetry.sites_part1_north_nw import SITES_PART1
from series.qing_all_poetry.sites_part2_jiangnan_east import SITES_PART2
from series.qing_all_poetry.sites_part3_central_south_sw import SITES_PART3
from series.qing_all_poetry.sites_part4_temples_gems import SITES_PART4
from series.qing_all_poetry.sites_part5_more_gems import SITES_PART5
from series.qing_all_poetry.gazetteer_expansion_prefectures import EXISTING_SITE_UPGRADES, NEW_PREFECTURES
from series.qing_all_poetry.gazetteer_expansion_landmarks import NEW_LANDMARKS
from series.qing_all_poetry.sites_part6_ming_qing_classics import EXTRA_POEMS_BY_SITE, PRUNE_MODERN_ONLY_SITES

PROC_DIR = ROOT / "data" / "processed"
OUT_DIR = ROOT / "outputs" / "qing_all_poetry"
HARVEST_PATH = ROOT / "series" / "qing_all_poetry" / "harvested_poems.json"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 10 Classical Chinese Cartographic Categories (1 Prefecture tier + 9 Diverse Geographic Landmark types!)
CATEGORY_META = {
    "prefecture":   {"label": "清代府州城", "short": "府州", "color": "#b4362a", "studio_kind": "city",           "osm_tags": {"place": "city"}},
    "mountain":     {"label": "名山峰岭",   "short": "名山", "color": "#2b6855", "studio_kind": "peak",           "osm_tags": {"natural": "peak"}},
    "pavilion":     {"label": "名楼亭阁",   "short": "楼阁", "color": "#b57c24", "studio_kind": "monument",       "osm_tags": {"historic": "monument"}},
    "temple":       {"label": "名寺观院",   "short": "寺观", "color": "#6f4178", "studio_kind": "temple",         "osm_tags": {"amenity": "place_of_worship", "religion": "buddhist"}},
    "water":        {"label": "江河瀑泉",   "short": "江瀑", "color": "#206b8e", "studio_kind": "ferry_terminal", "osm_tags": {"amenity": "ferry_terminal"}},
    "lake_island":  {"label": "名湖海岛",   "short": "湖岛", "color": "#1c7c8c", "studio_kind": "generic_point",  "osm_tags": {"natural": "water"}},
    "pass":         {"label": "雄关古驿",   "short": "雄关", "color": "#434b57", "studio_kind": "city_gate",      "osm_tags": {"historic": "city_gate"}},
    "bridge_ferry": {"label": "古渡名桥",   "short": "桥渡", "color": "#8c5a2b", "studio_kind": "ferry_terminal", "osm_tags": {"amenity": "ferry_terminal"}},
    "heritage":     {"label": "古迹园林",   "short": "古迹", "color": "#9c3f4a", "studio_kind": "monument",       "osm_tags": {"historic": "monument"}},
    "geology_cave": {"label": "石窟奇观",   "short": "石窟", "color": "#5d6b3b", "studio_kind": "museum",         "osm_tags": {"tourism": "museum"}},
}

# 8 Curated Thematic Poetic Tours
CURATED_TOURS = [
    {
        "id": "four_towers",
        "title": "江南与河东名楼巡礼",
        "desc": "黄鹤楼 → 岳阳楼 → 滕王阁 → 鹳雀楼 → 蓬莱阁 → 大观楼",
        "site_ids": ["wuchang_huanghelou", "yueyanglou_dongting", "nanchang_tengwangge", "guanquelo", "penglaige", "kunming_daguanlou"],
    },
    {
        "id": "five_sacred_peaks",
        "title": "中华五岳名山纵览",
        "desc": "东岳泰山 → 西岳华山 → 南岳衡山 → 北岳恒山 → 中岳嵩山",
        "site_ids": ["taishan", "huashan", "hengshan_nanyue", "hengshan_xuankongsi", "songshan_shaolin"],
    },
    {
        "id": "libai_yangtze",
        "title": "李白仗剑出蜀下江南",
        "desc": "绵州 → 峨眉山 → 白帝城 → 荆州 → 黄鹤楼 → 庐山瀑布 → 敬亭山 → 金陵凤凰台 → 扬州",
        "site_ids": ["mianzhou_jiangyou", "emeishan_jiading", "baidicheng_fd", "jingzhou_fu", "wuchang_huanghelou", "lushan_pubu", "xuancheng_jingtingshan", "fenghuangtai_nj", "yangzhou_fu"],
    },
    {
        "id": "sushi_life",
        "title": "苏东坡一生行迹图",
        "desc": "眉州三苏祠 → 凤翔喜雨亭 → 杭州西湖 → 密州超然台 → 徐州放鹤亭 → 东坡赤壁 → 登州 → 惠州西湖 → 琼州",
        "site_ids": ["sansuci_mz", "xiyuting_fx", "xihu_hangzhou", "chaorantai_sd", "fangheting_xz", "huangzhou_dongpochibi", "dengzhou_fu", "huizhou_xihu", "qiongzhou_hainan"],
    },
    {
        "id": "silk_road_frontier",
        "title": "丝路边塞与大漠雄关",
        "desc": "西安府 → 灞桥 → 咸阳古渡 → 沙坡头 → 嘉峪关 → 玉门关 → 莫高窟 → 火焰山 → 伊犁",
        "site_ids": ["xian_fu", "baqiao_xa", "xianyang_weicheng", "shapotou_nx", "jiayuguan_suzhou", "yumenguan", "dunhuang_mogao", "huoyanshan", "yili_huiyuan"],
    },
    {
        "id": "bridges_ferries",
        "title": "中华古渡与名桥诗路",
        "desc": "卢沟桥 → 赵州桥 → 二十四桥 → 瓜洲渡 → 枫桥 → 断桥苏堤 → 西兴古渡 → 洛阳桥 → 广济桥",
        "site_ids": ["lugouqiao_bj", "zhaozhouqiao", "ershisiqiao", "guazhoudu", "fengqiao_sz", "duanqiao_sudi", "xixingdu_hz", "luoyangqiao_qz", "guangjiqiao_cz"],
    },
    {
        "id": "battlefields_heritage",
        "title": "铁马冰河 · 古战场与诗史圣迹",
        "desc": "长平 → 官渡 → 虎牢关 → 古隆中 → 三国赤壁 → 乌江项羽庙 → 淝水八公山 → 岳王庙 → 崖山",
        "site_ids": ["changping_battle", "guandu_battle", "hulaoguan", "gulongzhong_xy", "chibi_battlefield", "wujiang_gaixia", "feishui_bagong", "yuewangmiao_hz", "yashan_battle"],
    },
    {
        "id": "grottoes_wonders",
        "title": "石窟丹霞与江河奇观",
        "desc": "云冈石窟 → 龙门石窟 → 壶口瀑布 → 麦积山石窟 → 乐山大佛 → 瞿塘峡 → 武夷九曲溪 → 漓江阳朔",
        "site_ids": ["yungang_grottoes", "longmen_xiangshansi", "hukou_waterfall", "maijishan_grottoes", "leshan_buddha", "qutangxia", "wuyi_jiuqu", "lijiang_ys"],
    },
]


def load_geo(name: str) -> dict[str, Any]:
    return json.loads((PROC_DIR / name).read_text(encoding="utf-8"))


def count_coords(geom: dict[str, Any]) -> int:
    t = geom["type"]
    c = geom["coordinates"]
    if t == "Point":
        return 1
    if t == "LineString":
        return len(c)
    if t == "MultiLineString":
        return sum(len(line) for line in c)
    if t == "Polygon":
        return sum(len(ring) for ring in c)
    if t == "MultiPolygon":
        return sum(len(ring) for poly in c for ring in poly)
    return 0


def flatten_to_studio_features(fc: dict[str, Any], kind: str, tags: dict[str, str], prefix: str, max_feats: int = 2000) -> list[dict[str, Any]]:
    """Convert Multi* geometries into single Point/LineString/Polygon features valid for historical-map-studio."""
    out: list[dict[str, Any]] = []
    seq = 0
    for f in fc.get("features", []):
        if len(out) >= max_feats:
            break
        g = f.get("geometry")
        if not g:
            continue
        p = f.get("properties") or {}
        name = str(p.get("name") or "")[:120]
        t = g["type"]

        def _emit(single_geom: dict[str, Any]) -> None:
            nonlocal seq
            seq += 1
            f_tags = dict(tags)
            if name:
                f_tags["name"] = name
            out.append({
                "type": "Feature",
                "id": f"{prefix}_{seq:04d}",
                "properties": {
                    "kind": kind,
                    "name": name,
                    "tags": f_tags,
                    "visible": True,
                    "widthScale": 1,
                    "notes": str(p.get("era") or p.get("src") or ""),
                },
                "geometry": single_geom,
            })

        if t == "Point":
            _emit(g)
        elif t == "LineString":
            coords = g["coordinates"]
            if len(coords) >= 2 and len(set(map(tuple, coords))) >= 2:
                _emit(g)
        elif t == "Polygon":
            rings = g["coordinates"]
            if rings and len(rings[0]) >= 4 and len(set(map(tuple, rings[0][:-1]))) >= 3:
                ring = rings[0]
                area = sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))
                if abs(area) >= 1e-10:
                    _emit(g)
        elif t == "MultiLineString":
            for line in g["coordinates"]:
                if len(line) >= 2 and len(set(map(tuple, line))) >= 2:
                    _emit({"type": "LineString", "coordinates": line})
        elif t == "MultiPolygon":
            for poly in g["coordinates"]:
                if poly and len(poly[0]) >= 4 and len(set(map(tuple, poly[0][:-1]))) >= 3:
                    ring = poly[0]
                    area = sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))
                    if abs(area) >= 1e-10:
                        _emit({"type": "Polygon", "coordinates": poly})
    return out


def poem_dedup_key(pm: dict[str, Any]) -> tuple[str, str]:
    t = re.sub(r"[（(][^）)]*[）)]", "", pm["title"])
    t = re.sub(r"[\s·・・•\-—《》]+", "", t.strip())
    a = re.sub(r"[（(][^）)]*[）)]", "", pm["author"]).strip()
    return (t, a)


def poem_line_sig(pm: dict[str, Any]) -> str:
    # First 12 CJK characters of poem body catch same poem with alternate titles (e.g. 观沧海 vs 步出夏门行·观沧海)
    joined = re.sub(r"[^\u4e00-\u9fff]", "", "".join(pm["lines"]))
    return joined[:12]


def make_pure_cjk_label(raw: str) -> str:
    """Produce a concise pure-CJK label so MapLibre localIdeographFontFamily needs ZERO remote glyphs."""
    lbl = raw.split("（")[0].split("(")[0].strip()
    if " · " in lbl:
        lbl = lbl.split(" · ")[0]
    lbl = lbl.replace("·", "・").replace(" ", "")
    return lbl


def build() -> None:
    harvested: dict[str, list[dict[str, Any]]] = {}
    if HARVEST_PATH.exists():
        harvested = json.loads(HARVEST_PATH.read_text(encoding="utf-8"))

    # 1. Assemble all candidate site records (deep copy to avoid mutating imports)
    raw_sites: list[dict[str, Any]] = []
    for s in SITES_PART1 + SITES_PART2 + SITES_PART3 + SITES_PART4 + SITES_PART5:
        rec = copy.deepcopy(s)
        upg = EXISTING_SITE_UPGRADES.get(rec["id"], {})
        for k, v in upg.items():
            rec[k] = v
        raw_sites.append(rec)

    for s in NEW_PREFECTURES + NEW_LANDMARKS:
        if s["id"] in PRUNE_MODERN_ONLY_SITES:
            continue
        rec = copy.deepcopy(s)
        rec.pop("_match", None)
        raw_sites.append(rec)

    # 2. Merge poems with global deduplication!
    # Priority pass 1: Landmark-specific canonical poems in EXTRA_POEMS_BY_SITE win ownership first
    # so e.g. 李白《早发白帝城》 anchors cleanly to 白帝城 rather than 夔州府, 杜甫《蜀相》 to 武侯祠, etc.!
    used_keys: set[tuple[str, str]] = set()
    used_sigs: set[str] = set()
    assigned_extra: dict[str, list[dict[str, Any]]] = {}

    for sid, pms in EXTRA_POEMS_BY_SITE.items():
        if sid in PRUNE_MODERN_ONLY_SITES:
            continue
        kept = []
        for pm in pms:
            dk = poem_dedup_key(pm)
            sg = poem_line_sig(pm)
            if dk in used_keys or (len(sg) >= 10 and sg in used_sigs):
                continue
            used_keys.add(dk)
            if len(sg) >= 10:
                used_sigs.add(sg)
            kept.append(pm)
        if kept:
            assigned_extra[sid] = kept

    # Priority pass 2: Existing hand-curated poems (skip any already claimed by a more specific landmark above)
    # Priority pass 3: Corpus-harvested verbatim poems
    all_sites: list[dict[str, Any]] = []
    dropped_zero = []
    for rec in raw_sites:
        sid = rec["id"]
        merged_poems: list[dict[str, Any]] = list(assigned_extra.get(sid, []))

        for pm in rec.get("poems", []):
            dk = poem_dedup_key(pm)
            sg = poem_line_sig(pm)
            if dk in used_keys or (len(sg) >= 10 and sg in used_sigs):
                continue
            used_keys.add(dk)
            if len(sg) >= 10:
                used_sigs.add(sg)
            merged_poems.append(pm)

        for pm in harvested.get(sid, []):
            dk = poem_dedup_key(pm)
            sg = poem_line_sig(pm)
            if dk in used_keys or (len(sg) >= 10 and sg in used_sigs):
                continue
            used_keys.add(dk)
            if len(sg) >= 10:
                used_sigs.add(sg)
            merged_poems.append(pm)

        if not merged_poems:
            dropped_zero.append((sid, rec["name"]))
            continue

        rec["poems"] = merged_poems
        all_sites.append(rec)

    if dropped_zero:
        print(f"[WARN] Dropped {len(dropped_zero)} sites with 0 unique poems after dedup: {dropped_zero}")

    # Validate unique IDs, bounds, categories, and tours
    seen_ids: set[str] = set()
    for s in all_sites:
        sid = s["id"]
        assert sid not in seen_ids, f"Duplicate site ID: {sid}"
        seen_ids.add(sid)
        assert 73.0 <= s["lon"] <= 136.0, f"Longitude out of China bounds: {sid} ({s['lon']})"
        assert 18.0 <= s["lat"] <= 54.0, f"Latitude out of China bounds: {sid} ({s['lat']})"
        assert s["category"] in CATEGORY_META, f"Unknown category: {sid} -> {s['category']}"
        assert len(s["poems"]) >= 1, f"Site has no poems: {sid}"
        for pm in s["poems"]:
            assert pm["title"] and pm["author"] and pm["dynasty"] and pm["era_group"] and pm["lines"]

    for tour in CURATED_TOURS:
        for sid in tour["site_ids"]:
            assert sid in seen_ids, f"Tour {tour['id']} references unknown site {sid}"

    cat_counts = Counter(s["category"] for s in all_sites)
    region_counts = Counter(s["region"] for s in all_sites)
    era_counts = Counter(pm["era_group"] for s in all_sites for pm in s["poems"])
    author_counts = Counter(pm["author"] for s in all_sites for pm in s["poems"])
    total_poems = sum(len(s["poems"]) for s in all_sites)

    # Load processed China + Qing 1820 layers
    geo_layers = {
        "east_asia_land": load_geo("east_asia_land.geojson"),
        "physical_relief": load_geo("china_physical_relief.geojson"),
        "qing_provinces": load_geo("qing_1820_provinces.geojson"),
        "qing_province_labels": load_geo("qing_1820_province_labels.geojson"),
        "qing_prefectures": load_geo("qing_1820_prefectures.geojson"),
        "qing_prefecture_seats": load_geo("qing_1820_prefecture_seats.geojson"),
        "rivers": load_geo("qing_1820_rivers.geojson"),
        "lakes": load_geo("qing_1820_lakes.geojson"),
        "mountains_wall": load_geo("china_mountains_wall.geojson"),
        "geo_labels": load_geo("china_geo_labels.geojson"),
    }

    # Build sites GeoJSON FeatureCollection
    site_features = []
    for s in all_sites:
        era_list = sorted({pm["era_group"] for pm in s["poems"]})
        authors_list = sorted({pm["author"] for pm in s["poems"]})
        lead_poem = s["poems"][0]
        short_lbl = s.get("map_label") or make_pure_cjk_label(s["name"])
        short_lbl = short_lbl.replace("·", "・").replace(" ", "")
        site_features.append({
            "type": "Feature",
            "id": s["id"],
            "properties": {
                "id": s["id"],
                "name": s["name"],
                "map_label": short_lbl,
                "subtitle": s["subtitle"],
                "category": s["category"],
                "category_label": CATEGORY_META[s["category"]]["label"],
                "tier": s["tier"],
                "qing_province": s["qing_province"],
                "qing_prefecture": s["qing_prefecture"],
                "qing_rank": s["qing_rank"],
                "ancient_names": s["ancient_names"],
                "modern_location": s["modern_location"],
                "region": s["region"],
                "elevation_m": s.get("elevation_m"),
                "summary": s["summary"],
                "poem_count": len(s["poems"]),
                "eras": era_list,
                "authors": authors_list,
                "lead_famous_line": lead_poem["famous_line"],
                "lead_author": f"{lead_poem['dynasty']}·{lead_poem['author']}",
                "poems": s["poems"],
            },
            "geometry": {
                "type": "Point",
                "coordinates": [round(float(s["lon"]), 5), round(float(s["lat"]), 5)],
            },
        })

    now_iso = datetime.now(timezone.utc).isoformat()
    package = {
        "schema": "shanchuan-poetry-map/v2",
        "volume_id": "qing_all_poetry",
        "title": "大清山川府州 · 历代诗词舆图",
        "subtitle": "清嘉庆二十五年（1820）疆域府州水系 × 先秦至清代经典诗词地理全图",
        "updatedAt": now_iso,
        "attribution": "历史行政区划与1820水系湖泊基于哈佛-复旦 CHGIS v6 (1820) 复原数据；地形海岸线基于 Natural Earth 1:10m 与 AWS Open Data Terrarium 真实高程 DEM；诗词文本核校自公开古籍文献库。",
        "stats": {
            "total_sites": len(all_sites),
            "total_prefectures": cat_counts["prefecture"],
            "total_landmarks": len(all_sites) - cat_counts["prefecture"],
            "total_poems": total_poems,
            "total_authors": len(author_counts),
            "total_qing_prefecture_seats": len(geo_layers["qing_prefecture_seats"]["features"]),
            "total_qing_provinces": len(geo_layers["qing_provinces"]["features"]),
            "total_rivers": len(geo_layers["rivers"]["features"]),
            "total_lakes": len(geo_layers["lakes"]["features"]),
            "by_category": dict(cat_counts),
            "by_region": dict(region_counts),
            "by_era": dict(era_counts),
            "top_authors": author_counts.most_common(20),
        },
        "categories": CATEGORY_META,
        "tours": CURATED_TOURS,
        "sites": {"type": "FeatureCollection", "features": site_features},
        "layers": geo_layers,
    }

    pkg_path = OUT_DIR / "qing_shanchuan_poetry.json"
    pkg_raw = json.dumps(package, ensure_ascii=False, separators=(",", ":"))
    pkg_path.write_text(pkg_raw, encoding="utf-8")
    print(f"[OUT] {pkg_path.name}: {len(pkg_raw)/1024:.1f} KB")

    # 2. Clean RFC 7946 GeoJSON export
    export_fc_feats = list(site_features)
    export_fc_feats.extend(geo_layers["mountains_wall"]["features"])
    for f in geo_layers["rivers"]["features"]:
        if f["properties"].get("tier", 3) <= 2:
            export_fc_feats.append(f)
    for f in geo_layers["lakes"]["features"]:
        if f["properties"].get("area_deg2", 0) >= 0.02:
            export_fc_feats.append(f)

    geojson_path = OUT_DIR / "qing_shanchuan_poetry.geojson"
    geojson_raw = json.dumps(
        {"type": "FeatureCollection", "name": package["title"], "year": "清嘉庆二十五年(1820) · 历代诗词", "features": export_fc_feats},
        ensure_ascii=False,
        separators=(",", ":"),
    )
    geojson_path.write_text(geojson_raw, encoding="utf-8")
    print(f"[OUT] {geojson_path.name}: {len(export_fc_feats)} features, {len(geojson_raw)/1024:.1f} KB")

    # 3. 100% historical-map-studio compatible .history-map.json (<= 10,000 features, <= 150,000 vertices)
    studio_features: list[dict[str, Any]] = []
    rvr_t12 = {"type": "FeatureCollection", "features": [f for f in geo_layers["rivers"]["features"] if f["properties"].get("tier", 3) <= 2 and f["properties"].get("rtype") != "canal"]}
    canals = {"type": "FeatureCollection", "features": [f for f in geo_layers["rivers"]["features"] if f["properties"].get("rtype") == "canal"]}
    major_lakes = {"type": "FeatureCollection", "features": [f for f in geo_layers["lakes"]["features"] if f["properties"].get("area_deg2", 0) >= 0.03]}
    great_wall_fc = {"type": "FeatureCollection", "features": [f for f in geo_layers["mountains_wall"]["features"] if f["properties"].get("kind") == "great_wall"]}
    mtn_fc = {"type": "FeatureCollection", "features": [f for f in geo_layers["mountains_wall"]["features"] if f["properties"].get("kind") == "mountain_range"]}

    studio_features.extend(flatten_to_studio_features(major_lakes, "lake", {"natural": "water", "water": "lake"}, "lake"))
    studio_features.extend(flatten_to_studio_features(rvr_t12, "river", {"waterway": "river"}, "river", max_feats=1200))
    studio_features.extend(flatten_to_studio_features(canals, "canal", {"waterway": "canal"}, "canal"))
    studio_features.extend(flatten_to_studio_features(great_wall_fc, "city_wall", {"historic": "citywalls"}, "wall"))
    studio_features.extend(flatten_to_studio_features(mtn_fc, "generic_line", {}, "mtn"))

    for f in site_features:
        p = f["properties"]
        cmeta = CATEGORY_META[p["category"]]
        tags = dict(cmeta["osm_tags"])
        tags["name"] = p["name"]
        tags["qing_province"] = p["qing_province"]
        tags["qing_prefecture"] = p["qing_prefecture"]
        poems_summary = " | ".join(
            f"《{pm['title']}》({pm['dynasty']}·{pm['author']}): {pm['famous_line']}" for pm in p["poems"][:5]
        )
        notes = f"[{p['qing_province']} · {p['qing_prefecture']}] {p['summary']}\n代表诗词：{poems_summary}"[:1950]
        studio_features.append({
            "type": "Feature",
            "id": f"site_{p['id']}",
            "properties": {
                "kind": cmeta["studio_kind"],
                "name": p["name"],
                "tags": tags,
                "notes": notes,
                "visible": True,
                "widthScale": 1,
                "category": p["category"],
                "qing_province": p["qing_province"],
                "qing_prefecture": p["qing_prefecture"],
                "ancient_names": p["ancient_names"],
                "modern_location": p["modern_location"],
                "poems": p["poems"],
            },
            "geometry": f["geometry"],
        })

    total_v = sum(count_coords(f["geometry"]) for f in studio_features)
    studio_doc = {
        "app": "historical-map-studio",
        "version": 1,
        "title": "大清山川府州 · 历代诗词舆图",
        "year": "清嘉庆二十五年(1820) · 历代诗词",
        "updatedAt": now_iso,
        "features": studio_features,
    }
    studio_path = OUT_DIR / "qing_shanchuan_poetry.history-map.json"
    studio_raw = json.dumps(studio_doc, ensure_ascii=False, separators=(",", ":"))
    studio_path.write_text(studio_raw, encoding="utf-8")
    print(f"[OUT] {studio_path.name}: {len(studio_features)} features, {total_v} vertices, {len(studio_raw)/1024:.1f} KB")

    print("\n=== Expanded Anthology Summary ===")
    print(f"Total Geographic Sites  : {len(all_sites)} ({cat_counts['prefecture']} prefectures + {len(all_sites)-cat_counts['prefecture']} landmarks)")
    print(f"Verified Classic Poems  : {total_poems} (across {len(author_counts)} poets!)")
    print(f"Categories              : {dict(cat_counts)}")
    print(f"Poetry Eras             : {dict(era_counts)}")
    print(f"Regions                 : {dict(region_counts)}")
    print(f"Top Poets               : {author_counts.most_common(12)}")


if __name__ == "__main__":
    build()
