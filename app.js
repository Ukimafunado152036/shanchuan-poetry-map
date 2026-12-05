// 大清山川府州 · 历代诗词舆图 — MapLibre GL JS 交互引擎（免 Token · 离线可用）
// 兼容本地 HTTP 服务与单文件离线 HTML（自动检测 window.__EMBEDDED_PACKAGE__）

const DATA_URL = "./data/qing_shanchuan_poetry.json?v=3";
const HISTORY_MAP_URL = "./data/qing_shanchuan_poetry.history-map.json";
const GEOJSON_URL = "./data/qing_shanchuan_poetry.geojson";

const REGION_JUMPS = [
  { name: "九州全国全图", center: [105.2, 35.2], zoom: 3.7 },
  { name: "江南吴越 · 运河", center: [119.5, 31.0], zoom: 6.4 },
  { name: "荆楚湖广 · 江湖", center: [113.0, 29.8], zoom: 6.2 },
  { name: "齐鲁中原 · 河洛", center: [115.4, 35.6], zoom: 6.0 },
  { name: "关中秦陇 · 三晋", center: [109.2, 35.8], zoom: 5.8 },
  { name: "巴蜀天府 · 三峡", center: [106.2, 30.5], zoom: 6.0 },
  { name: "赣鄱闽台 · 东南", center: [117.6, 26.2], zoom: 6.0 },
  { name: "岭南百越 · 琼崖", center: [112.2, 23.0], zoom: 6.0 },
  { name: "西域朔漠 · 丝路", center: [92.5, 40.5], zoom: 4.8 },
  { name: "京畿燕赵 · 关东", center: [120.5, 41.5], zoom: 5.3 },
  { name: "云贵高原 · 苍洱", center: [103.5, 25.8], zoom: 6.0 },
  { name: "雪域青藏 · 昆仑", center: [91.5, 32.5], zoom: 5.0 },
];

const ERA_ORDER = ["全部", "先秦两汉", "魏晋南北朝", "唐", "宋", "元明清"];
const CAT_ORDER = [
  "all", "prefecture", "mountain", "pavilion", "temple",
  "water", "lake_island", "pass", "bridge_ferry", "heritage", "geology_cave",
];
const SITE_LOD_LAYERS = [
  "sites-prefecture-t1",
  "sites-prefecture-t2",
  "sites-landmarks-t1",
  "sites-landmarks-t2",
];
const SITE_ALL_LAYERS = [...SITE_LOD_LAYERS, "sites-filtered-override"];

let pkg = null;
let allSites = [];
let siteById = new Map();
let filteredSites = [];
let lastCoords = { lng: 106.5, lat: 34.4 };

const state = {
  theme: "qinglv",
  is3D: false,
  lodMode: true,
  modernOpacity: 0,
  peeking: false,
  category: "all",
  era: "全部",
  region: "all",
  query: "",
  selectedId: null,
  verticalReading: false,
  activeTour: null,
  tourIndex: 0,
  showAllList: false,
};

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

function escapeHtml(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function haversineKm(lon1, lat1, lon2, lat2) {
  const R = 6371;
  const toRad = (d) => (d * Math.PI) / 180;
  const dLat = toRad(lat2 - lat1);
  const dLon = toRad(lon2 - lon1);
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(a)));
}

// ===== Draw crisp HiDPI classical Chinese map icons onto offscreen Canvas =====
function registerClassicalIcons(map) {
  const makeIcon = (name, drawFn, size = 48) => {
    const c = document.createElement("canvas");
    c.width = size;
    c.height = size;
    const ctx = c.getContext("2d");
    drawFn(ctx, size);
    const imgData = ctx.getImageData(0, 0, size, size);
    if (map.hasImage(name)) map.removeImage(name);
    map.addImage(name, imgData, { pixelRatio: 2 });
  };

  // 1a. Imperial / Provincial Capital Prefecture (双框朱砂城印)
  makeIcon("ico-prefecture-1", (ctx, s) => {
    const p = 7;
    ctx.shadowColor = "rgba(25,18,12,0.35)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#b4362a";
    ctx.fillRect(p, p, s - 2 * p, s - 2 * p);
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fdf6e4";
    ctx.lineWidth = 2.4;
    ctx.strokeRect(p + 1, p + 1, s - 2 * p - 2, s - 2 * p - 2);
    ctx.strokeStyle = "#f4d3a1";
    ctx.lineWidth = 1.6;
    ctx.strokeRect(p + 6, p + 6, s - 2 * (p + 6), s - 2 * (p + 6));
    ctx.fillStyle = "#fff8e8";
    ctx.beginPath();
    ctx.arc(s / 2, s / 2, 4.2, 0, Math.PI * 2);
    ctx.fill();
  });

  // 1b. Regular Qing Prefecture / Zhilizhou (方形朱砂城印)
  makeIcon("ico-prefecture-2", (ctx, s) => {
    const p = 10;
    ctx.shadowColor = "rgba(25,18,12,0.3)";
    ctx.shadowBlur = 3;
    ctx.fillStyle = "#c03e30";
    ctx.fillRect(p, p, s - 2 * p, s - 2 * p);
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fdf6e4";
    ctx.lineWidth = 2.2;
    ctx.strokeRect(p + 1, p + 1, s - 2 * p - 2, s - 2 * p - 2);
    ctx.fillStyle = "#fdf6e4";
    ctx.fillRect(s / 2 - 4, s / 2 - 4, 8, 8);
  });

  // 2. Famous Pavilion / Tower (鎏金重檐楼阁印)
  makeIcon("ico-pavilion", (ctx, s) => {
    ctx.shadowColor = "rgba(25,18,12,0.32)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#b67b22";
    ctx.beginPath();
    ctx.arc(s / 2, s / 2, 16, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fff8e6";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Stylized double eaves pavilion
    ctx.fillStyle = "#fff9ec";
    ctx.beginPath();
    ctx.moveTo(s / 2, 12);
    ctx.lineTo(s / 2 + 10, 20);
    ctx.lineTo(s / 2 - 10, 20);
    ctx.closePath();
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(s / 2 - 8, 22);
    ctx.lineTo(s / 2 + 8, 22);
    ctx.lineTo(s / 2 + 12, 27);
    ctx.lineTo(s / 2 - 12, 27);
    ctx.closePath();
    ctx.fill();
    ctx.fillRect(s / 2 - 6, 27, 12, 7);
  });

  // 3. Temple / Academy (古刹宝塔印)
  makeIcon("ico-temple", (ctx, s) => {
    ctx.shadowColor = "rgba(25,18,12,0.32)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#6f4178";
    ctx.beginPath();
    ctx.arc(s / 2, s / 2, 15.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fbf4e6";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Stylized 3-tier pagoda silhouette
    ctx.fillStyle = "#fff8ec";
    ctx.fillRect(s / 2 - 1.2, 11, 2.4, 5);
    [
      [16, 12],
      [21, 17],
      [27, 22],
    ].forEach(([y, w]) => {
      ctx.beginPath();
      ctx.moveTo(s / 2, y - 3);
      ctx.lineTo(s / 2 + w / 2, y + 2);
      ctx.lineTo(s / 2 - w / 2, y + 2);
      ctx.closePath();
      ctx.fill();
    });
    ctx.fillRect(s / 2 - 5, 29, 10, 5);
  });

  // 4. Sacred Mountain (石绿三峰山岳印)
  makeIcon("ico-mountain", (ctx, s) => {
    ctx.shadowColor = "rgba(20,35,30,0.35)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#2b6855";
    ctx.beginPath();
    ctx.moveTo(s / 2, 8);
    ctx.lineTo(s - 7, s - 10);
    ctx.lineTo(7, s - 10);
    ctx.closePath();
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#f9f3e2";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Inner snow/mist ridge highlight
    ctx.fillStyle = "#f6efe0";
    ctx.beginPath();
    ctx.moveTo(s / 2, 13);
    ctx.lineTo(s / 2 + 5, 22);
    ctx.lineTo(s / 2, 19.5);
    ctx.lineTo(s / 2 - 5, 22);
    ctx.closePath();
    ctx.fill();
  });

  // 5. Famous River / Lake / Ferry (石青水波印)
  makeIcon("ico-water", (ctx, s) => {
    ctx.shadowColor = "rgba(18,34,42,0.32)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#236c8f";
    ctx.beginPath();
    ctx.arc(s / 2, s / 2, 15, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#f9f5ea";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Stylized double waves
    ctx.strokeStyle = "#fffaf0";
    ctx.lineWidth = 2.2;
    ctx.lineCap = "round";
    [21, 27].forEach((y) => {
      ctx.beginPath();
      ctx.moveTo(14, y);
      ctx.quadraticCurveTo(19, y - 4, 24, y);
      ctx.quadraticCurveTo(29, y + 4, 34, y);
      ctx.stroke();
    });
  });

  // 6. Strategic Pass (玄铁城堞雄关印)
  makeIcon("ico-pass", (ctx, s) => {
    const cx = s / 2;
    ctx.shadowColor = "rgba(15,18,22,0.35)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#3e4752";
    ctx.beginPath();
    ctx.moveTo(cx, 8);
    ctx.lineTo(s - 8, cx);
    ctx.lineTo(cx, s - 8);
    ctx.lineTo(8, cx);
    ctx.closePath();
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#f7eedb";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Gate arch
    ctx.fillStyle = "#f9f2e3";
    ctx.fillRect(cx - 6, cx - 4, 12, 9);
    ctx.fillStyle = "#3e4752";
    ctx.beginPath();
    ctx.arc(cx, cx + 5, 3.2, Math.PI, 0);
    ctx.fill();
  });

  // 7. Lake / Island / Sea (碧青明湖舟屿印)
  makeIcon("ico-lake_island", (ctx, s) => {
    const cx = s / 2;
    ctx.shadowColor = "rgba(12,48,54,0.32)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#1c7c8c";
    ctx.beginPath();
    ctx.arc(cx, cx, 15.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#f6f3e4";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Island silhouette + lake ripple
    ctx.fillStyle = "#fff9ec";
    ctx.beginPath();
    ctx.moveTo(cx - 9, 25);
    ctx.quadraticCurveTo(cx, 13, cx + 9, 25);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = "#d9f6f8";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(13, 29.5);
    ctx.quadraticCurveTo(cx, 33, 35, 29.5);
    ctx.stroke();
  });

  // 8. Historic Bridge / Ferry (赭石古桥拱影印)
  makeIcon("ico-bridge_ferry", (ctx, s) => {
    const cx = s / 2;
    ctx.shadowColor = "rgba(42,26,12,0.34)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#8c5a2b";
    ctx.beginPath();
    ctx.arc(cx, cx, 15.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fbf4e3";
    ctx.lineWidth = 2.2;
    ctx.stroke();
    // Arched stone bridge + water line
    ctx.strokeStyle = "#fff8e8";
    ctx.lineWidth = 2.6;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(13, 27);
    ctx.quadraticCurveTo(cx, 14, 35, 27);
    ctx.stroke();
    ctx.lineWidth = 2.0;
    ctx.beginPath();
    ctx.moveTo(16, 29);
    ctx.arc(cx, 29, 6, Math.PI, 0, false);
    ctx.stroke();
  });

  // 9. Historic Heritage / Battlefield / Garden (胭脂古迹牌坊印)
  makeIcon("ico-heritage", (ctx, s) => {
    const p = 9;
    ctx.shadowColor = "rgba(48,14,20,0.34)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#9c3f4a";
    ctx.beginPath();
    ctx.roundRect ? ctx.roundRect(p, p, s - 2 * p, s - 2 * p, 6) : ctx.rect(p, p, s - 2 * p, s - 2 * p);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#fcf4e4";
    ctx.lineWidth = 2.1;
    ctx.stroke();
    // Classical memorial pailou arch
    ctx.fillStyle = "#fff8eb";
    ctx.fillRect(14, 15, 20, 3.2);
    ctx.fillRect(16, 20, 16, 2.2);
    ctx.fillRect(17, 18, 2.6, 15);
    ctx.fillRect(28.4, 18, 2.6, 15);
  });

  // 10. Grottoes / Caves / Geological Wonders (苔绿石窟奇岩印)
  makeIcon("ico-geology_cave", (ctx, s) => {
    const cx = s / 2;
    ctx.shadowColor = "rgba(24,32,14,0.34)";
    ctx.shadowBlur = 4;
    ctx.fillStyle = "#5d6b3b";
    ctx.beginPath();
    ctx.moveTo(cx, 8);
    ctx.lineTo(s - 7, 18);
    ctx.lineTo(s - 9, s - 9);
    ctx.lineTo(9, s - 9);
    ctx.lineTo(7, 18);
    ctx.closePath();
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = "#f9f3e2";
    ctx.lineWidth = 2.1;
    ctx.stroke();
    // Cave arch niche
    ctx.fillStyle = "#fcf6e6";
    ctx.beginPath();
    ctx.arc(cx, 29, 6.5, Math.PI, 0);
    ctx.lineTo(cx + 6.5, 34);
    ctx.lineTo(cx - 6.5, 34);
    ctx.closePath();
    ctx.fill();
  });
}

// ===== Build MapLibre Style (Zero Blocking External Tiles · Instant Offline Blue-Green Relief) =====
function buildInitialStyle() {
  return {
    version: 8,
    glyphs: "https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf",
    sources: {
      osm_raster: {
        type: "raster",
        tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
        tileSize: 256,
        attribution: "© OpenStreetMap contributors",
      },
      esri_sat: {
        type: "raster",
        tiles: [
          "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        ],
        tileSize: 256,
        attribution: "Esri World Imagery",
      },
      east_asia_land: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      physical_relief: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      qing_provinces: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      qing_province_labels: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      qing_prefectures: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      qing_prefecture_seats: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      rivers: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      lakes: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      mountains_wall: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      geo_labels: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      sites: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      selected_site: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      tour_route: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
      tour_stops: { type: "geojson", data: { type: "FeatureCollection", features: [] } },
    },
    layers: [
      // 1. Classical Sea / Ocean Background
      { id: "bg-sea", type: "background", paint: { "background-color": "#c0d6d9" } },

      // 2. Surrounding East Asia Landmass (muted antique scroll tone)
      {
        id: "land-east-asia",
        type: "fill",
        source: "east_asia_land",
        paint: { "fill-color": "#e5decb", "fill-outline-color": "#c4bba4" },
      },

      // 3. Official CHGIS 1820 Qing Dynasty Empire & Province Fill
      {
        id: "qing-prov-fill",
        type: "fill",
        source: "qing_provinces",
        paint: {
          "fill-color": [
            "match",
            ["get", "zone"],
            "proper18", "#f4ecd9",
            "manchuria", "#efe6cf",
            "#ede4cc",
          ],
          "fill-opacity": 0.96,
        },
      },

      // 4. Offline Classical Blue-Green Watercolor Relief (Real Natural Earth 10m Mountain/Plateau/Desert/Plain Polygons!)
      // Works instantaneously in <50ms even with zero external tile access!
      {
        id: "physical-relief-fill",
        type: "fill",
        source: "physical_relief",
        paint: {
          "fill-color": [
            "match",
            ["get", "rkind"],
            "mountain", "#54826f",
            "plateau", "#c4be96",
            "desert", "#e0ca9b",
            "plain", "#d6e2c3",
            "basin", "#dce2c8",
            "#d7d4be",
          ],
          "fill-opacity": [
            "match",
            ["get", "rkind"],
            "mountain", 0.25,
            "plateau", 0.30,
            "desert", 0.36,
            0.22,
          ],
        },
      },

      // 5. Modern Basemap Reference Layers (visibility: "none" by default -> ZERO blocking requests on startup!)
      {
        id: "modern-osm",
        type: "raster",
        source: "osm_raster",
        layout: { visibility: "none" },
        paint: { "raster-opacity": 0.9 },
      },
      {
        id: "modern-sat",
        type: "raster",
        source: "esri_sat",
        layout: { visibility: "none" },
        paint: { "raster-opacity": 0.92 },
      },

      // 6. Qing 1820 Prefecture Polygons (314 prefectures — subtle dashed borders, toggleable)
      {
        id: "qing-pref-border",
        type: "line",
        source: "qing_prefectures",
        layout: { visibility: "none" },
        paint: {
          "line-color": "#947c5d",
          "line-width": ["interpolate", ["linear"], ["zoom"], 4, 0.5, 8, 1.2],
          "line-dasharray": [3, 2],
          "line-opacity": 0.55,
        },
      },

      // 7. Qing 1820 Province Borders (subtle antique cinnabar-sepia)
      {
        id: "qing-prov-border",
        type: "line",
        source: "qing_provinces",
        paint: {
          "line-color": "#9a664b",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3, 0.9, 7, 1.8],
          "line-opacity": 0.72,
        },
      },

      // 8. Qing 1820 Historic Lakes (expansive historical Dongting, Poyang, Taihu, Qinghai...)
      {
        id: "lakes-fill",
        type: "fill",
        source: "lakes",
        paint: { "fill-color": "#87bac6", "fill-opacity": 0.92 },
      },
      {
        id: "lakes-outline",
        type: "line",
        source: "lakes",
        paint: { "line-color": "#4b8394", "line-width": 0.9, "line-opacity": 0.85 },
      },

      // 9. Qing 1820 Historic Rivers (Tier 3 -> Tier 2 -> Tier 1 -> Grand Canal)
      {
        id: "rivers-t3",
        type: "line",
        source: "rivers",
        minzoom: 5.2,
        filter: ["==", ["get", "tier"], 3],
        paint: {
          "line-color": "#6ba3b8",
          "line-width": ["interpolate", ["linear"], ["zoom"], 5.2, 0.6, 9, 1.4],
          "line-opacity": 0.7,
        },
      },
      {
        id: "rivers-t2",
        type: "line",
        source: "rivers",
        filter: ["all", ["==", ["get", "tier"], 2], ["==", ["get", "rtype"], "river"]],
        paint: {
          "line-color": "#4588a4",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.5, 0.8, 7, 1.8, 10, 2.8],
          "line-opacity": 0.84,
        },
      },
      {
        id: "rivers-t1",
        type: "line",
        source: "rivers",
        filter: ["all", ["==", ["get", "tier"], 1], ["==", ["get", "rtype"], "river"]],
        layout: { "line-cap": "round", "line-join": "round" },
        paint: {
          "line-color": "#266c8c",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.2, 1.6, 6, 2.7, 10, 4.2],
          "line-opacity": 0.95,
        },
      },
      {
        id: "rivers-canal",
        type: "line",
        source: "rivers",
        filter: ["==", ["get", "rtype"], "canal"],
        layout: { "line-cap": "round", "line-join": "round" },
        paint: {
          "line-color": "#1a5c7a",
          "line-width": ["interpolate", ["linear"], ["zoom"], 4, 1.8, 8, 3.2],
          "line-dasharray": [4, 1.5],
          "line-opacity": 0.95,
        },
      },
      // Optional post-1855 modern Yellow River comparison line
      {
        id: "modern-yellow-river",
        type: "line",
        source: "rivers",
        filter: ["==", ["get", "rtype"], "modern_yellow"],
        layout: { visibility: "none" },
        paint: {
          "line-color": "#d48422",
          "line-width": ["interpolate", ["linear"], ["zoom"], 4, 2.0, 8, 3.4],
          "line-dasharray": [5, 3],
          "line-opacity": 0.9,
        },
      },

      // 10. Mountain Range Spines (invisible guide for curved cartographic labels over real DEM relief) & Great Wall
      {
        id: "mountain-ranges-line",
        type: "line",
        source: "mountains_wall",
        filter: ["==", ["get", "kind"], "mountain_range"],
        paint: {
          "line-color": "#4f6b5b",
          "line-width": 1,
          "line-opacity": 0.0,
        },
      },
      {
        id: "great-wall-base",
        type: "line",
        source: "mountains_wall",
        filter: ["==", ["get", "kind"], "great_wall"],
        paint: {
          "line-color": "#6f4e2e",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.5, 2.2, 7, 3.8],
          "line-opacity": 0.82,
        },
      },
      {
        id: "great-wall-crenel",
        type: "line",
        source: "mountains_wall",
        filter: ["==", ["get", "kind"], "great_wall"],
        paint: {
          "line-color": "#f3e6ca",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.5, 1.0, 7, 1.8],
          "line-dasharray": [2, 2],
          "line-opacity": 0.85,
        },
      },

      // 11. Cartographic Labels (Seas, Major Rivers, Mountain Ranges, Qing Provinces)
      {
        id: "mountain-ranges-label",
        type: "symbol",
        source: "mountains_wall",
        filter: ["==", ["get", "kind"], "mountain_range"],
        layout: {
          "symbol-placement": "line-center",
          "text-field": ["get", "name"],
          "text-font": ["Noto Sans Regular"],
          "text-size": ["interpolate", ["linear"], ["zoom"], 3.5, 11, 6, 13.5],
          "text-letter-spacing": 0.35,
          "text-allow-overlap": false,
        },
        paint: {
          "text-color": "#395749",
          "text-halo-color": "rgba(246,240,226,0.82)",
          "text-halo-width": 1.6,
        },
      },
      {
        id: "geo-labels-layer",
        type: "symbol",
        source: "geo_labels",
        layout: {
          "text-field": ["get", "name"],
          "text-font": ["Noto Sans Regular"],
          "text-size": [
            "match",
            ["get", "ltype"],
            "sea", 14,
            "plateau_label", 13,
            11.5,
          ],
          "text-letter-spacing": ["match", ["get", "ltype"], "sea", 0.45, 0.2],
          "text-optional": true,
        },
        paint: {
          "text-color": [
            "match",
            ["get", "ltype"],
            "sea", "#3d6e7e",
            "river_label", "#1f5f7e",
            "#7a6a52",
          ],
          "text-halo-color": "rgba(246,240,226,0.75)",
          "text-halo-width": 1.4,
        },
      },
      {
        id: "qing-prov-labels",
        type: "symbol",
        source: "qing_province_labels",
        layout: {
          "text-field": ["get", "name"],
          "text-font": ["Noto Sans Regular"],
          "text-size": ["interpolate", ["linear"], ["zoom"], 3.5, 12, 6, 15],
          "text-letter-spacing": 0.3,
          "text-optional": true,
        },
        paint: {
          "text-color": "rgba(130, 62, 46, 0.65)",
          "text-halo-color": "rgba(246,240,226,0.75)",
          "text-halo-width": 1.5,
        },
      },

      // 12. Optional All 301 CHGIS 1820 Qing Prefecture Background Seats
      {
        id: "qing-all-seats-dot",
        type: "circle",
        source: "qing_prefecture_seats",
        layout: { visibility: "none" },
        paint: {
          "circle-radius": ["interpolate", ["linear"], ["zoom"], 4, 2.5, 8, 4.5],
          "circle-color": "#614e3d",
          "circle-stroke-color": "#f9f3e3",
          "circle-stroke-width": 1,
          "circle-opacity": 0.85,
        },
      },
      {
        id: "qing-all-seats-label",
        type: "symbol",
        source: "qing_prefecture_seats",
        minzoom: 5.8,
        layout: {
          visibility: "none",
          "text-field": ["get", "name"],
          "text-font": ["Noto Sans Regular"],
          "text-size": 10.5,
          "text-offset": [0, 0.9],
          "text-anchor": "top",
          "text-optional": true,
        },
        paint: {
          "text-color": "#5d4c3c",
          "text-halo-color": "rgba(248,243,230,0.9)",
          "text-halo-width": 1.3,
        },
      },

      // 13. Active Poetic Tour Route & Numbered Stops
      {
        id: "tour-route-glow",
        type: "line",
        source: "tour_route",
        paint: {
          "line-color": "#f6d78a",
          "line-width": 6,
          "line-opacity": 0.45,
        },
      },
      {
        id: "tour-route-line",
        type: "line",
        source: "tour_route",
        layout: { "line-cap": "round", "line-join": "round" },
        paint: {
          "line-color": "#b4362a",
          "line-width": 2.8,
          "line-dasharray": [3, 2],
        },
      },
      {
        id: "tour-stops-circle",
        type: "circle",
        source: "tour_stops",
        paint: {
          "circle-radius": 11,
          "circle-color": "#b4362a",
          "circle-stroke-color": "#fae2a8",
          "circle-stroke-width": 2.2,
        },
      },

      // 14. Selected Site Luminous Vermilion Halo Ring
      {
        id: "selected-halo",
        type: "circle",
        source: "selected_site",
        paint: {
          "circle-radius": 20,
          "circle-color": "rgba(180, 54, 42, 0.16)",
          "circle-stroke-color": "#b4362a",
          "circle-stroke-width": 2.5,
        },
      },

      // 15. Zoom-Tiered Progressive Poetry Sites (Far = ONLY Qing Prefectures; Close = 9 Diverse Landmark Categories!)
      // Shared icon & text color expressions across all 10 classical categories
      ...(() => {
        const iconImageExpr = [
          "case",
          ["all", ["==", ["get", "category"], "prefecture"], ["==", ["get", "tier"], 1]], "ico-prefecture-1",
          ["==", ["get", "category"], "prefecture"], "ico-prefecture-2",
          ["==", ["get", "category"], "mountain"], "ico-mountain",
          ["==", ["get", "category"], "pavilion"], "ico-pavilion",
          ["==", ["get", "category"], "temple"], "ico-temple",
          ["==", ["get", "category"], "water"], "ico-water",
          ["==", ["get", "category"], "lake_island"], "ico-lake_island",
          ["==", ["get", "category"], "pass"], "ico-pass",
          ["==", ["get", "category"], "bridge_ferry"], "ico-bridge_ferry",
          ["==", ["get", "category"], "heritage"], "ico-heritage",
          "ico-geology_cave",
        ];
        const textColorExpr = [
          "match",
          ["get", "category"],
          "prefecture", "#6e1c15",
          "mountain", "#1c4a3c",
          "pavilion", "#72490d",
          "temple", "#4c2654",
          "water", "#174b66",
          "lake_island", "#125763",
          "pass", "#2d343d",
          "bridge_ferry", "#633c18",
          "heritage", "#70242d",
          "#3f4a24",
        ];
        return [
          // 15a. Tier-1 Qing Imperial & Provincial Capital Prefectures (visible from farthest national view!)
          {
            id: "sites-prefecture-t1",
            type: "symbol",
            source: "sites",
            minzoom: 2.5,
            filter: ["all", ["==", ["get", "category"], "prefecture"], ["==", ["get", "tier"], 1]],
            layout: {
              "icon-image": "ico-prefecture-1",
              "icon-size": ["interpolate", ["linear"], ["zoom"], 3.2, 0.72, 6.0, 0.96, 9.0, 1.06],
              "icon-allow-overlap": true,
              "symbol-sort-key": 1,
              "text-field": ["get", "map_label"],
              "text-font": ["Noto Sans Regular"],
              "text-size": ["interpolate", ["linear"], ["zoom"], 3.4, 12.2, 6.5, 14.0],
              "text-offset": [0, 1.12],
              "text-anchor": "top",
              "text-optional": true,
              "text-padding": 3,
            },
            paint: {
              "text-color": "#6e1c15",
              "text-halo-color": "rgba(252, 248, 236, 0.95)",
              "text-halo-width": 1.9,
            },
          },
          // 15b. Tier-2 Historic Qing Prefectures & Zhilizhou (appear smoothly from zoom 4.3+)
          {
            id: "sites-prefecture-t2",
            type: "symbol",
            source: "sites",
            minzoom: 4.3,
            filter: ["all", ["==", ["get", "category"], "prefecture"], ["!=", ["get", "tier"], 1]],
            layout: {
              "icon-image": "ico-prefecture-2",
              "icon-size": ["interpolate", ["linear"], ["zoom"], 4.3, 0.52, 6.5, 0.84, 9.0, 0.98],
              "icon-allow-overlap": true,
              "symbol-sort-key": 2,
              "text-field": ["get", "map_label"],
              "text-font": ["Noto Sans Regular"],
              "text-size": ["interpolate", ["linear"], ["zoom"], 4.4, 10.6, 6.8, 12.4],
              "text-offset": [0, 1.05],
              "text-anchor": "top",
              "text-optional": true,
              "text-padding": 3,
            },
            paint: {
              "icon-opacity": ["interpolate", ["linear"], ["zoom"], 4.3, 0.1, 4.8, 1.0],
              "text-opacity": ["interpolate", ["linear"], ["zoom"], 4.3, 0.1, 4.8, 1.0],
              "text-color": "#7c261e",
              "text-halo-color": "rgba(252, 248, 236, 0.94)",
              "text-halo-width": 1.7,
            },
          },
          // 15c. Tier-1 Major Geographic Landmarks (hidden at far zoom; fade in smoothly at zoom 6.0+!)
          {
            id: "sites-landmarks-t1",
            type: "symbol",
            source: "sites",
            minzoom: 5.9,
            filter: ["all", ["!=", ["get", "category"], "prefecture"], ["==", ["get", "tier"], 1]],
            layout: {
              "icon-image": iconImageExpr,
              "icon-size": ["interpolate", ["linear"], ["zoom"], 5.9, 0.68, 7.5, 0.92, 10.0, 1.04],
              "icon-allow-overlap": true,
              "symbol-sort-key": 3,
              "text-field": ["get", "map_label"],
              "text-font": ["Noto Sans Regular"],
              "text-size": ["interpolate", ["linear"], ["zoom"], 5.9, 11.2, 8.0, 12.8],
              "text-offset": [0, 1.1],
              "text-anchor": "top",
              "text-optional": true,
              "text-padding": 3,
            },
            paint: {
              "icon-opacity": ["interpolate", ["linear"], ["zoom"], 5.9, 0.05, 6.4, 1.0],
              "text-opacity": ["interpolate", ["linear"], ["zoom"], 5.9, 0.05, 6.4, 1.0],
              "text-color": textColorExpr,
              "text-halo-color": "rgba(252, 248, 236, 0.94)",
              "text-halo-width": 1.7,
            },
          },
          // 15d. Tier-2 Intimate Local Landmarks (bridges, ferries, temples, springs, caves, gardens; fade in at zoom 7.0+!)
          {
            id: "sites-landmarks-t2",
            type: "symbol",
            source: "sites",
            minzoom: 6.9,
            filter: ["all", ["!=", ["get", "category"], "prefecture"], ["!=", ["get", "tier"], 1]],
            layout: {
              "icon-image": iconImageExpr,
              "icon-size": ["interpolate", ["linear"], ["zoom"], 6.9, 0.64, 8.5, 0.86, 10.5, 0.98],
              "icon-allow-overlap": true,
              "symbol-sort-key": 4,
              "text-field": ["get", "map_label"],
              "text-font": ["Noto Sans Regular"],
              "text-size": ["interpolate", ["linear"], ["zoom"], 6.9, 10.6, 8.8, 12.0],
              "text-offset": [0, 1.05],
              "text-anchor": "top",
              "text-optional": true,
              "text-padding": 3,
            },
            paint: {
              "icon-opacity": ["interpolate", ["linear"], ["zoom"], 6.9, 0.05, 7.5, 1.0],
              "text-opacity": ["interpolate", ["linear"], ["zoom"], 6.9, 0.05, 7.5, 1.0],
              "text-color": textColorExpr,
              "text-halo-color": "rgba(252, 248, 236, 0.94)",
              "text-halo-width": 1.6,
            },
          },
          // 15e. Filtered / Search / Tour / Non-LOD Override Layer (shows all matching results at any zoom!)
          {
            id: "sites-filtered-override",
            type: "symbol",
            source: "sites",
            minzoom: 2.5,
            layout: {
              visibility: "none",
              "icon-image": iconImageExpr,
              "icon-size": ["interpolate", ["linear"], ["zoom"], 3.2, 0.56, 6.0, 0.84, 9.0, 1.0],
              "icon-allow-overlap": true,
              "symbol-sort-key": ["get", "tier"],
              "text-field": ["get", "map_label"],
              "text-font": ["Noto Sans Regular"],
              "text-size": ["interpolate", ["linear"], ["zoom"], 3.5, 10.5, 6.5, 12.4],
              "text-offset": [0, 1.08],
              "text-anchor": "top",
              "text-optional": true,
              "text-padding": 3,
            },
            paint: {
              "text-color": textColorExpr,
              "text-halo-color": "rgba(252, 248, 236, 0.94)",
              "text-halo-width": 1.7,
            },
          },
        ];
      })(),
    ],
  };
}

// ===== Initialize MapLibre GL JS (localIdeographFontFamily guarantees 100% offline CJK rendering!) =====
const map = new maplibregl.Map({
  container: "map",
  style: buildInitialStyle(),
  center: [106.5, 34.4],
  zoom: 3.9,
  minZoom: 2.8,
  maxZoom: 15.5,
  pitch: 0,
  localIdeographFontFamily:
    "'Noto Serif CJK SC', 'Source Han Serif SC', 'Songti SC', 'STSong', 'SimSun', 'Microsoft YaHei', serif",
});

map.addControl(new maplibregl.NavigationControl({ visualizePitch: true }), "bottom-right");
map.addControl(new maplibregl.ScaleControl({ maxWidth: 110, unit: "metric" }), "bottom-right");

const hoverPopup = new maplibregl.Popup({
  closeButton: false,
  closeOnClick: false,
  offset: 16,
});

// ===== Lazy Optional Real Elevation DEM Hillshade (Never Blocks Initial Map Load!) =====
let demAttached = false;
function ensureOptionalDEM() {
  if (demAttached || !styleReady) return;
  demAttached = true;
  try {
    if (!map.getSource("terrarium_dem")) {
      map.addSource("terrarium_dem", {
        type: "raster-dem",
        tiles: ["https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"],
        encoding: "terrarium",
        tileSize: 256,
        maxzoom: 14,
      });
    }
    const demChecked = document.querySelector('input[data-layer="hillshade"]')?.checked ?? true;
    const showHillshade = demChecked && (state.theme === "qinglv" || state.theme === "shuimo");
    if (!map.getLayer("dem-hillshade") && map.getLayer("modern-osm")) {
      map.addLayer(
        {
          id: "dem-hillshade",
          type: "hillshade",
          source: "terrarium_dem",
          layout: { visibility: showHillshade ? "visible" : "none" },
          paint: {
            "hillshade-shadow-color": state.theme === "shuimo" ? "#3e464b" : "#2b565c",
            "hillshade-highlight-color": state.theme === "shuimo" ? "#ffffff" : "#fbf6e8",
            "hillshade-accent-color": state.theme === "shuimo" ? "#6e777b" : "#4f7c66",
            "hillshade-exaggeration": 0.58,
            "hillshade-illumination-direction": 315,
          },
        },
        "modern-osm"
      );
    }
  } catch (err) {
    console.warn("Optional DEM hillshade skipped:", err);
  }
}

// ===== Theme & Modern Reference Overlay Logic =====
function applyVisualTheme() {
  if (!styleReady) return;
  const theme = state.theme;
  const effectiveModernOp = state.peeking ? 1.0 : state.modernOpacity / 100;

  if (theme === "osm") {
    map.setLayoutProperty("modern-osm", "visibility", "visible");
    map.setPaintProperty("modern-osm", "raster-opacity", 0.94);
    map.setLayoutProperty("modern-sat", "visibility", "none");
    if (map.getLayer("dem-hillshade")) map.setLayoutProperty("dem-hillshade", "visibility", "none");
    return;
  }
  if (theme === "satellite") {
    map.setLayoutProperty("modern-osm", "visibility", "none");
    map.setLayoutProperty("modern-sat", "visibility", "visible");
    map.setPaintProperty("modern-sat", "raster-opacity", 0.95);
    if (map.getLayer("dem-hillshade")) map.setLayoutProperty("dem-hillshade", "visibility", "none");
    return;
  }

  // Classical themes (qinglv / shuimo) + optional modern peek/overlay
  if (effectiveModernOp > 0.01) {
    map.setLayoutProperty("modern-osm", "visibility", "visible");
    map.setPaintProperty("modern-osm", "raster-opacity", effectiveModernOp);
  } else {
    map.setLayoutProperty("modern-osm", "visibility", "none");
  }
  map.setLayoutProperty("modern-sat", "visibility", "none");

  const demChecked = document.querySelector('input[data-layer="hillshade"]')?.checked ?? true;
  if (map.getLayer("physical-relief-fill")) {
    map.setLayoutProperty("physical-relief-fill", "visibility", demChecked ? "visible" : "none");
  }
  if (map.getLayer("dem-hillshade")) {
    map.setLayoutProperty("dem-hillshade", "visibility", demChecked ? "visible" : "none");
  }

  if (theme === "qinglv") {
    map.setPaintProperty("bg-sea", "background-color", "#c0d6d9");
    map.setPaintProperty("land-east-asia", "fill-color", "#e5decb");
    map.setPaintProperty("qing-prov-fill", "fill-color", [
      "match", ["get", "zone"], "proper18", "#f4ecd9", "manchuria", "#efe6cf", "#ede4cc",
    ]);
    map.setPaintProperty("physical-relief-fill", "fill-color", [
      "match", ["get", "rkind"],
      "mountain", "#54826f", "plateau", "#c4be96", "desert", "#e0ca9b",
      "plain", "#d6e2c3", "basin", "#dce2c8", "#d7d4be",
    ]);
    if (map.getLayer("dem-hillshade")) {
      map.setPaintProperty("dem-hillshade", "hillshade-shadow-color", "#2b565c");
      map.setPaintProperty("dem-hillshade", "hillshade-highlight-color", "#fbf6e8");
      map.setPaintProperty("dem-hillshade", "hillshade-accent-color", "#4f7c66");
    }
    map.setPaintProperty("rivers-t1", "line-color", "#266c8c");
    map.setPaintProperty("lakes-fill", "fill-color", "#87bac6");
  } else {
    // 水墨舆图风 (Ink-Wash Classical Atlas)
    map.setPaintProperty("bg-sea", "background-color", "#d2d9dc");
    map.setPaintProperty("land-east-asia", "fill-color", "#e9e7e0");
    map.setPaintProperty("qing-prov-fill", "fill-color", [
      "match", ["get", "zone"], "proper18", "#f6f4ee", "manchuria", "#f1efe8", "#eeece5",
    ]);
    map.setPaintProperty("physical-relief-fill", "fill-color", [
      "match", ["get", "rkind"],
      "mountain", "#757e82", "plateau", "#c8c9c4", "desert", "#dcd9cf",
      "plain", "#e6e7e2", "basin", "#e3e4df", "#dcdcd7",
    ]);
    if (map.getLayer("dem-hillshade")) {
      map.setPaintProperty("dem-hillshade", "hillshade-shadow-color", "#3e464b");
      map.setPaintProperty("dem-hillshade", "hillshade-highlight-color", "#ffffff");
      map.setPaintProperty("dem-hillshade", "hillshade-accent-color", "#6e777b");
    }
    map.setPaintProperty("rivers-t1", "line-color", "#3e5e70");
    map.setPaintProperty("lakes-fill", "fill-color", "#9fb4be");
  }
}

function toggle3DTerrain() {
  state.is3D = !state.is3D;
  $("#btn-3d").classList.toggle("active", state.is3D);
  if (state.is3D) {
    ensureOptionalDEM();
    if (map.getSource("terrarium_dem")) {
      map.setTerrain({ source: "terrarium_dem", exaggeration: 2.2 });
    }
    map.easeTo({ pitch: 48, duration: 750 });
  } else {
    map.setTerrain(null);
    map.easeTo({ pitch: 0, bearing: 0, duration: 600 });
  }
}

// ===== Zoom-Tiered LOD Visibility Controller (Far = ONLY Qing Prefectures; Close = All Landmarks!) =====
function isFilteredOverrideActive() {
  if (!state.lodMode) return true;
  if (state.activeTour) return true;
  if (state.query.trim().length > 0) return true;
  if (state.category !== "all" && state.category !== "prefecture") return true;
  return false;
}

function syncSiteLayerLOD() {
  if (!styleReady) return;
  const override = isFilteredOverrideActive();
  SITE_LOD_LAYERS.forEach((lid) => {
    if (map.getLayer(lid)) map.setLayoutProperty(lid, "visibility", override ? "none" : "visible");
  });
  if (map.getLayer("sites-filtered-override")) {
    map.setLayoutProperty("sites-filtered-override", "visibility", override ? "visible" : "none");
  }
  updateCoordsHUD();
}

function updateCoordsHUD() {
  const z = map.getZoom();
  let stage;
  if (isFilteredOverrideActive()) {
    stage = state.activeTour
      ? "诗路漫游：沿途站点全览"
      : !state.lodMode
      ? "全览模式：府州与全部地标"
      : "检索/分类筛选：已显露匹配地标";
  } else if (z < 5.9) {
    stage = "远景：仅标清代府州（放大至 6.0+ 渐显地标）";
  } else if (z < 6.9) {
    stage = "中景：府州 + 重点名胜地标（放大至 7.0+ 显全部）";
  } else {
    stage = "近景：府州与九类精细地标全览";
  }
  $("#coords-hud").textContent =
    `东经 ${lastCoords.lng.toFixed(2)}° · 北纬 ${lastCoords.lat.toFixed(2)}° · 缩放 ${z.toFixed(1)} ｜ ${stage}`;
}

// ===== Filtering & Rendering Site List =====
function applyFilters() {
  state.showAllList = false;
  const q = state.query.trim().toLowerCase();
  filteredSites = allSites.filter((feat) => {
    const p = feat.properties;
    if (state.category !== "all" && p.category !== state.category) return false;
    if (state.era !== "全部" && !p.eras.includes(state.era)) return false;
    if (state.region !== "all" && p.region !== state.region) return false;
    if (q) {
      const hay = [
        p.name,
        p.subtitle,
        p.qing_province,
        p.qing_prefecture,
        p.modern_location,
        ...(p.ancient_names || []),
        ...(p.authors || []),
        ...(p.poems || []).map((pm) => `${pm.title} ${pm.author} ${pm.famous_line} ${pm.lines.join(" ")}`),
      ]
        .join(" ")
        .toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  if (map.getSource("sites")) {
    map.getSource("sites").setData({ type: "FeatureCollection", features: filteredSites });
  }
  const filteredPoems = filteredSites.reduce((acc, f) => acc + (f.properties.poem_count || 0), 0);
  $("#filter-count").textContent = `共 ${filteredSites.length} 处 · ${filteredPoems} 首`;
  syncSiteLayerLOD();
  renderSiteList();
}

function renderSiteList() {
  const box = $("#site-list");
  if (!filteredSites.length) {
    box.innerHTML = `<div style="padding:18px;text-align:center;color:#7a6f5d;font-size:12.5px;">未找到符合条件的名胜或诗词，试试清空筛选或搜索“李白”“苏轼”“西湖”“黄鹤楼”。</div>`;
    return;
  }
  const catColors = pkg.categories;
  const limit = state.showAllList ? filteredSites.length : Math.min(120, filteredSites.length);
  const shown = filteredSites.slice(0, limit);

  box.innerHTML =
    shown
      .map((f) => {
        const p = f.properties;
        const c = catColors[p.category]?.color || "#b4362a";
        const sel = p.id === state.selectedId ? "selected" : "";
        return `
        <div class="site-item ${sel}" data-id="${escapeHtml(p.id)}" style="border-left-color:${c}">
          <div class="site-item-top">
            <span class="site-item-name">${escapeHtml(p.name)}</span>
            <span class="site-item-badge">${p.poem_count} 首</span>
          </div>
          <div class="site-item-meta">${escapeHtml(p.qing_province)} · ${escapeHtml(p.qing_prefecture)} · ${escapeHtml(p.category_label)}</div>
          <div class="site-item-quote">「${escapeHtml(p.lead_famous_line)}」</div>
        </div>`;
      })
      .join("") +
    (limit < filteredSites.length
      ? `<button id="btn-show-more-sites" class="btn-secondary-full" style="margin-top:6px;">展开全部（余 ${filteredSites.length - limit} 处）</button>`
      : "");

  box.querySelectorAll(".site-item").forEach((el) => {
    el.onclick = () => selectSite(el.dataset.id, true);
  });
  const moreBtn = $("#btn-show-more-sites");
  if (moreBtn) {
    moreBtn.onclick = () => {
      state.showAllList = true;
      renderSiteList();
    };
  }
}

// ===== Open Right Poetry Appreciation Scroll Drawer =====
function highlightPoemLine(line, famousLine) {
  if (!famousLine) return false;
  const cleanLine = line.replace(/[，。？！；、：“”（）《》【】\s]/g, "");
  const cleanFam = famousLine.replace(/[，。？！；、：“”（）《》【】\s…]/g, "");
  if (cleanLine.length < 4) return false;
  return cleanFam.includes(cleanLine) || cleanLine.includes(cleanFam.slice(0, 8));
}

function selectSite(siteId, fly = true) {
  const feat = siteById.get(siteId);
  if (!feat) return;
  state.selectedId = siteId;
  const p = feat.properties;
  const [lon, lat] = feat.geometry.coordinates;

  if (map.getSource("selected_site")) {
    map.getSource("selected_site").setData({ type: "FeatureCollection", features: [feat] });
  }
  if (fly) {
    const minTarget = p.category === "prefecture" ? 6.4 : 8.0;
    const targetZoom = Math.max(map.getZoom(), minTarget);
    map.flyTo({ center: [lon, lat], zoom: Math.min(targetZoom, 9.4), speed: 1.35, curve: 1.25 });
  }

  // Highlight active item in sidebar
  $$(".site-item").forEach((el) => el.classList.toggle("selected", el.dataset.id === siteId));

  // Populate Poetry Scroll Drawer
  const catMeta = pkg.categories[p.category];
  $("#d-cat-badge").textContent = catMeta?.label || p.category_label;
  $("#d-cat-badge").style.background = catMeta?.color || "#b4362a";
  $("#d-region-badge").textContent = p.region;
  $("#d-name").textContent = p.name;
  $("#d-subtitle").textContent = p.subtitle;

  const elevEl = $("#d-elev");
  if (p.elevation_m) {
    elevEl.textContent = `海拔 ${p.elevation_m} m`;
    elevEl.hidden = false;
  } else {
    elevEl.hidden = true;
  }

  $("#d-qing").textContent = `${p.qing_province} · ${p.qing_prefecture}`;
  $("#d-rank").textContent = p.qing_rank;
  $("#d-aliases").innerHTML = (p.ancient_names || [])
    .map((a) => `<span class="alias-tag">${escapeHtml(a)}</span>`)
    .join("");
  $("#d-modern").textContent = `${p.modern_location}（${lon.toFixed(3)}°E, ${lat.toFixed(3)}°N）`;
  $("#d-summary").textContent = p.summary;
  $("#d-poem-count").textContent = `收录 ${p.poems.length} 篇`;

  // Render poems (matching active era first if filtered)
  const sortedPoems = [...p.poems].sort((a, b) => {
    const ma = state.era !== "全部" && a.era_group === state.era ? 0 : 1;
    const mb = state.era !== "全部" && b.era_group === state.era ? 0 : 1;
    return ma - mb;
  });

  const poemsBox = $("#d-poems");
  poemsBox.classList.toggle("vertical", state.verticalReading);
  poemsBox.innerHTML = sortedPoems
    .map((pm) => {
      const linesHtml = pm.lines
        .map((ln) => {
          const isHl = highlightPoemLine(ln, pm.famous_line);
          return `<div class="line ${isHl ? "hl" : ""}">${escapeHtml(ln)}</div>`;
        })
        .join("");
      return `
        <article class="poem-card">
          <div class="poem-head">
            <span class="poem-title">《${escapeHtml(pm.title)}》</span>
            <span class="poem-author">${escapeHtml(pm.dynasty)} · ${escapeHtml(pm.author)}</span>
          </div>
          <div class="poem-famous-banner">名句：${escapeHtml(pm.famous_line)}</div>
          <div class="poem-body">${linesHtml}</div>
          ${pm.note ? `<div class="poem-note">【笺注】${escapeHtml(pm.note)}</div>` : ""}
        </article>`;
    })
    .join("");

  // If a Qing Prefecture is opened, list all geographic landmarks inside this prefecture so user can zoom straight into them!
  const prefWrap = $("#d-pref-landmarks-wrap");
  const prefBox = $("#d-pref-landmarks");
  if (p.category === "prefecture") {
    const prefBase = p.qing_prefecture.replace(/（.*?）/g, "").replace(/直隶州|直隶厅|府|州|厅/g, "");
    const inside = allSites
      .filter((f) => {
        const fp = f.properties;
        if (fp.id === siteId || fp.category === "prefecture") return false;
        const fpPref = fp.qing_prefecture.replace(/（.*?）/g, "");
        return fpPref === p.qing_prefecture || (prefBase.length >= 2 && fpPref.startsWith(prefBase));
      })
      .sort((a, b) => a.properties.tier - b.properties.tier || b.properties.poem_count - a.properties.poem_count);
    if (inside.length) {
      prefWrap.hidden = false;
      prefBox.innerHTML = inside
        .map(
          (lf) => `
          <button class="nearby-btn" data-id="${escapeHtml(lf.properties.id)}">
            <strong>${escapeHtml(lf.properties.name)}</strong>
            <span>${escapeHtml(lf.properties.category_label)} · ${lf.properties.poem_count} 首诗词</span>
          </button>`
        )
        .join("");
      prefBox.querySelectorAll(".nearby-btn").forEach((b) => {
        b.onclick = () => selectSite(b.dataset.id, true);
      });
    } else {
      prefWrap.hidden = true;
    }
  } else {
    prefWrap.hidden = true;
  }

  // Compute 4 nearest neighboring poetry sites
  const nearby = allSites
    .filter((f) => f.properties.id !== siteId)
    .map((f) => {
      const [nl, na] = f.geometry.coordinates;
      return { feat: f, km: haversineKm(lon, lat, nl, na) };
    })
    .sort((a, b) => a.km - b.km)
    .slice(0, 4);

  const nearbyBox = $("#d-nearby");
  nearbyBox.innerHTML = nearby
    .map(
      ({ feat: nf, km }) => `
      <button class="nearby-btn" data-id="${escapeHtml(nf.properties.id)}">
        <strong>${escapeHtml(nf.properties.name)}</strong>
        <span>${escapeHtml(nf.properties.category_label)} · 距约 ${Math.round(km)} km</span>
      </button>`
    )
    .join("");
  nearbyBox.querySelectorAll(".nearby-btn").forEach((b) => {
    b.onclick = () => selectSite(b.dataset.id, true);
  });

  $("#drawer-scroll").scrollTop = 0;
  $("#poetry-drawer").classList.add("open");
  $("#poetry-drawer").setAttribute("aria-hidden", "false");
}

function closeDrawer() {
  $("#poetry-drawer").classList.remove("open");
  $("#poetry-drawer").setAttribute("aria-hidden", "true");
}

// ===== Curated Poetic Tour Itinerary Mode =====
function startTour(tourId) {
  const tour = pkg.tours.find((t) => t.id === tourId);
  if (!tour) return;
  state.activeTour = tour;
  state.tourIndex = 0;

  const coords = [];
  const stopFeats = [];
  tour.site_ids.forEach((sid, idx) => {
    const f = siteById.get(sid);
    if (!f) return;
    coords.push(f.geometry.coordinates);
    stopFeats.push({
      type: "Feature",
      properties: { step: idx + 1, id: sid, name: f.properties.name },
      geometry: f.geometry,
    });
  });

  map.getSource("tour_route").setData({
    type: "FeatureCollection",
    features: [{ type: "Feature", properties: { title: tour.title }, geometry: { type: "LineString", coordinates: coords } }],
  });
  map.getSource("tour_stops").setData({ type: "FeatureCollection", features: stopFeats });

  $$(".tour-card").forEach((c) => c.classList.toggle("active", c.dataset.tour === tourId));
  $("#tour-banner").hidden = false;
  $("#tour-banner-title").textContent = tour.title;
  syncSiteLayerLOD();
  goTourStep(0);
}

function goTourStep(idx) {
  if (!state.activeTour) return;
  const total = state.activeTour.site_ids.length;
  state.tourIndex = ((idx % total) + total) % total;
  const sid = state.activeTour.site_ids[state.tourIndex];
  $("#tour-banner-step").textContent = `第 ${state.tourIndex + 1} / ${total} 站`;
  selectSite(sid, true);
}

function exitTour() {
  state.activeTour = null;
  $("#tour-banner").hidden = true;
  $$(".tour-card").forEach((c) => c.classList.remove("active"));
  map.getSource("tour_route").setData({ type: "FeatureCollection", features: [] });
  map.getSource("tour_stops").setData({ type: "FeatureCollection", features: [] });
  syncSiteLayerLOD();
}

// ===== Build Sidebar Controls =====
function populateUI() {
  const st = pkg.stats;
  $("#st-sites").textContent = st.total_sites;
  $("#st-poems").textContent = st.total_poems;
  $("#st-seats").textContent = st.total_qing_prefecture_seats;
  $("#st-rivers").textContent = st.total_rivers;

  // Category chips
  const catBox = $("#cat-chips");
  catBox.innerHTML = CAT_ORDER.map((cid) => {
    if (cid === "all") {
      return `<button class="chip active" data-cat="all">全部 (${st.total_sites})</button>`;
    }
    const meta = pkg.categories[cid];
    const cnt = st.by_category[cid] || 0;
    return `<button class="chip" data-cat="${cid}"><i class="dot" style="background:${meta.color}"></i>${meta.short} (${cnt})</button>`;
  }).join("");
  catBox.querySelectorAll(".chip").forEach((btn) => {
    btn.onclick = () => {
      state.category = btn.dataset.cat;
      catBox.querySelectorAll(".chip").forEach((b) => b.classList.toggle("active", b === btn));
      applyFilters();
    };
  });

  // Era chips
  const eraBox = $("#era-chips");
  eraBox.innerHTML = ERA_ORDER.map((era) => {
    const label = era === "全部" ? "全时代" : `${era} (${st.by_era[era] || 0})`;
    return `<button class="chip ${era === "全部" ? "active" : ""}" data-era="${era}">${label}</button>`;
  }).join("");
  eraBox.querySelectorAll(".chip").forEach((btn) => {
    btn.onclick = () => {
      state.era = btn.dataset.era;
      eraBox.querySelectorAll(".chip").forEach((b) => b.classList.toggle("active", b === btn));
      applyFilters();
      if (state.selectedId) selectSite(state.selectedId, false);
    };
  });

  // Region dropdown
  const regSel = $("#region-select");
  Object.entries(st.by_region).forEach(([reg, cnt]) => {
    const opt = document.createElement("option");
    opt.value = reg;
    opt.textContent = `${reg}（${cnt} 处）`;
    regSel.appendChild(opt);
  });
  regSel.onchange = () => {
    state.region = regSel.value;
    applyFilters();
  };

  // Curated tours
  const tourBox = $("#tour-list");
  tourBox.innerHTML = pkg.tours
    .map(
      (t) => `
      <div class="tour-card" data-tour="${escapeHtml(t.id)}">
        <h4>${escapeHtml(t.title)}</h4>
        <p>${escapeHtml(t.desc)}</p>
        <span class="tour-stops-pill">共 ${t.site_ids.length} 站 · 点击启程</span>
      </div>`
    )
    .join("");
  tourBox.querySelectorAll(".tour-card").forEach((card) => {
    card.onclick = () => startTour(card.dataset.tour);
  });

  // Region jump buttons
  const jumpBox = $("#region-jumps");
  jumpBox.innerHTML = REGION_JUMPS.map(
    (j, i) => `<button class="jump-btn" data-idx="${i}">${escapeHtml(j.name)}</button>`
  ).join("");
  jumpBox.querySelectorAll(".jump-btn").forEach((btn) => {
    btn.onclick = () => {
      const j = REGION_JUMPS[Number(btn.dataset.idx)];
      map.flyTo({ center: j.center, zoom: j.zoom, speed: 1.3 });
    };
  });
}

// ===== File Download Helpers =====
function downloadJSON(obj, filename) {
  const blob = new Blob([JSON.stringify(obj, null, 2)], { type: "application/json;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

async function downloadExport(url, fallbackObj, filename) {
  if (fallbackObj && window.__EMBEDDED_PACKAGE__) {
    downloadJSON(fallbackObj, filename);
    return;
  }
  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error("fetch failed");
    const data = await res.json();
    downloadJSON(data, filename);
  } catch {
    if (fallbackObj) downloadJSON(fallbackObj, filename);
  }
}

// ===== Wire Events =====
function wireUIEvents() {
  $("#btn-toggle-sidebar").onclick = () => {
    $("#sidebar").classList.toggle("collapsed");
    setTimeout(() => map.resize(), 260);
  };

  $$(".tab").forEach((t) => {
    t.onclick = () => {
      $$(".tab").forEach((x) => x.classList.toggle("active", x === t));
      $$(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === `tab-${t.dataset.tab}`));
    };
  });

  const searchEl = $("#search-input");
  const clearBtn = $("#btn-clear-search");
  searchEl.oninput = () => {
    state.query = searchEl.value;
    clearBtn.hidden = !state.query;
    applyFilters();
  };
  clearBtn.onclick = () => {
    searchEl.value = "";
    state.query = "";
    clearBtn.hidden = true;
    applyFilters();
  };

  $("#btn-reset-filters").onclick = () => {
    state.category = "all";
    state.era = "全部";
    state.region = "all";
    state.query = "";
    searchEl.value = "";
    clearBtn.hidden = true;
    $("#region-select").value = "all";
    $$("#cat-chips .chip").forEach((b) => b.classList.toggle("active", b.dataset.cat === "all"));
    $$("#era-chips .chip").forEach((b) => b.classList.toggle("active", b.dataset.era === "全部"));
    applyFilters();
  };

  $("#theme-select").onchange = (e) => {
    state.theme = e.target.value;
    applyVisualTheme();
  };

  $("#btn-3d").onclick = toggle3DTerrain;

  const opSlider = $("#modern-opacity");
  opSlider.oninput = () => {
    state.modernOpacity = Number(opSlider.value);
    $("#modern-opacity-val").textContent = `${state.modernOpacity}%`;
    applyVisualTheme();
  };

  // Hold Space or button to peek modern map
  const peekBtn = $("#btn-peek");
  const setPeek = (on) => {
    if (state.peeking === on) return;
    state.peeking = on;
    peekBtn.classList.toggle("active", on);
    applyVisualTheme();
  };
  peekBtn.onmousedown = () => setPeek(true);
  peekBtn.onmouseup = () => setPeek(false);
  peekBtn.onmouseleave = () => setPeek(false);
  peekBtn.ontouchstart = () => setPeek(true);
  peekBtn.ontouchend = () => setPeek(false);

  window.addEventListener("keydown", (e) => {
    if (e.code === "Space" && document.activeElement?.tagName !== "INPUT") {
      e.preventDefault();
      setPeek(true);
    } else if (e.key === "Escape") {
      closeDrawer();
    }
  });
  window.addEventListener("keyup", (e) => {
    if (e.code === "Space") setPeek(false);
  });

  $("#btn-random").onclick = () => {
    const pool = filteredSites.length ? filteredSites : allSites;
    if (!pool.length) return;
    const pick = pool[Math.floor(Math.random() * pool.length)];
    selectSite(pick.properties.id, true);
  };

  $("#btn-close-drawer").onclick = closeDrawer;
  $("#btn-zoom-site").onclick = () => {
    if (!state.selectedId) return;
    const f = siteById.get(state.selectedId);
    if (f) map.flyTo({ center: f.geometry.coordinates, zoom: 9.2, speed: 1.3 });
  };
  $("#btn-layout-mode").onclick = (e) => {
    state.verticalReading = !state.verticalReading;
    e.target.classList.toggle("active", state.verticalReading);
    e.target.textContent = state.verticalReading ? "横排阅读" : "竖排雅读";
    $("#d-poems").classList.toggle("vertical", state.verticalReading);
  };

  $("#btn-tour-prev").onclick = () => goTourStep(state.tourIndex - 1);
  $("#btn-tour-next").onclick = () => goTourStep(state.tourIndex + 1);
  $("#btn-tour-exit").onclick = exitTour;

  // Zoom-tiered LOD toggle
  const lodToggle = $("#toggle-lod-mode");
  if (lodToggle) {
    lodToggle.onchange = () => {
      state.lodMode = lodToggle.checked;
      syncSiteLayerLOD();
    };
  }

  // Layer toggles
  const LAYER_GROUPS = {
    hillshade: ["physical-relief-fill", "dem-hillshade"],
    rivers: ["rivers-t1", "rivers-t2", "rivers-t3", "rivers-canal"],
    lakes: ["lakes-fill", "lakes-outline"],
    mountains: ["mountain-ranges-line", "mountain-ranges-label", "great-wall-base", "great-wall-crenel"],
    provinces: ["qing-prov-fill", "qing-prov-border"],
    prefectures: ["qing-pref-border"],
    all_seats: ["qing-all-seats-dot", "qing-all-seats-label"],
    modern_yellow: ["modern-yellow-river"],
    geo_labels: ["geo-labels-layer", "qing-prov-labels"],
  };
  $$('input[data-layer]').forEach((cb) => {
    cb.onchange = () => {
      if (!styleReady) return;
      const vis = cb.checked ? "visible" : "none";
      (LAYER_GROUPS[cb.dataset.layer] || []).forEach((lid) => {
        if (map.getLayer(lid)) map.setLayoutProperty(lid, "visibility", vis);
      });
    };
  });

  // Export downloads
  $("#dl-history-map").onclick = () =>
    downloadExport(HISTORY_MAP_URL, window.__EMBEDDED_HISTORY_MAP__ || null, "qing_shanchuan_poetry.history-map.json");
  $("#dl-geojson").onclick = () =>
    downloadExport(GEOJSON_URL, pkg?.sites || null, "qing_shanchuan_poetry.geojson");
  $("#dl-full-json").onclick = () => downloadJSON(pkg, "qing_shanchuan_poetry.json");
}

// ===== Instant Decoupled Boot (NEVER Waits on External Tile Servers!) =====
let styleReady = false;
let mapHydrated = false;
let mapInteractionsBound = false;

function bindMapInteractionsOnce() {
  if (mapInteractionsBound) return;
  mapInteractionsBound = true;

  const onSiteEnter = (e) => {
    map.getCanvas().style.cursor = "pointer";
    const f = e.features?.[0];
    if (!f || !pkg) return;
    const p = siteById.get(f.properties.id)?.properties;
    if (!p) return;
    const catMeta = pkg.categories[p.category];
    hoverPopup
      .setLngLat(f.geometry.coordinates)
      .setHTML(`
        <div class="pop-head">
          <span class="pop-title">${escapeHtml(p.name)}</span>
          <span class="pop-cat" style="background:${catMeta?.color || "#b4362a"}">${escapeHtml(catMeta?.short || "")}</span>
        </div>
        <div class="pop-qing">${escapeHtml(p.qing_province)} · ${escapeHtml(p.qing_prefecture)}</div>
        <div class="pop-quote">「${escapeHtml(p.lead_famous_line)}」<br/><small style="color:#7d623b;">—— ${escapeHtml(p.lead_author)}</small></div>
        <div class="pop-foot">收录 ${p.poem_count} 首诗词 · 点击展卷赏析 →</div>
      `)
      .addTo(map);
  };
  const onSiteLeave = () => {
    map.getCanvas().style.cursor = "";
    hoverPopup.remove();
  };
  const onSiteClick = (e) => {
    const f = e.features?.[0];
    if (f) selectSite(f.properties.id, true);
  };

  SITE_ALL_LAYERS.forEach((lid) => {
    map.on("mouseenter", lid, onSiteEnter);
    map.on("mouseleave", lid, onSiteLeave);
    map.on("click", lid, onSiteClick);
  });

  map.on("mouseenter", "qing-all-seats-dot", (e) => {
    map.getCanvas().style.cursor = "pointer";
    const f = e.features?.[0];
    if (!f) return;
    const p = f.properties;
    hoverPopup
      .setLngLat(f.geometry.coordinates)
      .setHTML(`
        <div class="pop-head"><span class="pop-title">${escapeHtml(p.name)}</span></div>
        <div class="pop-qing">清嘉庆二十五年（1820）· ${escapeHtml(p.province)} ${escapeHtml(p.type)}</div>
        <div style="font-size:11.5px;color:#555;">今地：${escapeHtml(p.modern || "—")}</div>
      `)
      .addTo(map);
  });
  map.on("mouseleave", "qing-all-seats-dot", () => {
    map.getCanvas().style.cursor = "";
    hoverPopup.remove();
  });

  map.on("mousemove", (e) => {
    lastCoords = { lng: e.lngLat.lng, lat: e.lngLat.lat };
    updateCoordsHUD();
  });
  map.on("zoom", updateCoordsHUD);

  // Gracefully ignore optional third-party tile failures (e.g. AWS DEM / OSM / Esri blocked offline)
  map.on("error", (ev) => {
    console.warn("Non-fatal map tile warning:", ev?.error?.message || ev);
  });
}

function hydrateMapIfReady() {
  if (!styleReady || !pkg || mapHydrated) return;
  mapHydrated = true;
  registerClassicalIcons(map);
  Object.entries(pkg.layers).forEach(([key, fc]) => {
    if (map.getSource(key)) map.getSource(key).setData(fc);
  });
  if (map.getSource("sites")) {
    map.getSource("sites").setData({ type: "FeatureCollection", features: filteredSites });
  }
  applyVisualTheme();
  syncSiteLayerLOD();
  bindMapInteractionsOnce();
  // Lazily add real-elevation DEM hillshade after vector map is already visible!
  setTimeout(ensureOptionalDEM, 600);
}

// 1. Wire UI & fetch self-hosted data IMMEDIATELY (parallel with WebGL init!)
wireUIEvents();
(async () => {
  try {
    if (window.__EMBEDDED_PACKAGE__) {
      pkg = window.__EMBEDDED_PACKAGE__;
    } else {
      const res = await fetch(DATA_URL);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      pkg = await res.json();
    }
    allSites = pkg.sites.features;
    siteById = new Map(allSites.map((f) => [f.properties.id, f]));
    populateUI();
    applyFilters();
    hydrateMapIfReady();
  } catch (err) {
    console.error("Failed to load poetry atlas data:", err);
    $("#site-list").innerHTML = `<div style="padding:16px;color:#b4362a;">未能加载山川诗词数据包：${escapeHtml(err.message)}</div>`;
  }
})();

// 2. Hydrate WebGL canvas immediately on `style.load` (fires in ~30ms without waiting for remote tiles!)
map.on("style.load", () => {
  styleReady = true;
  hydrateMapIfReady();
});
if (map.style && map.style._loaded) {
  styleReady = true;
  hydrateMapIfReady();
}
