# 中国山川府州与诗词舆图 · 第一卷（大清山川府州 × 历代诗词）

**[在线打开地图](https://ukimafunado152036.github.io/shanchuan-poetry-map/)**

在真实 WGS-84 地理底图上重现 **清嘉庆二十五年（1820）中国完整山川、府州城与水系**，汇聚先秦两汉、魏晋南北朝、唐、宋、元明清历代经典诗词。点击任意府州、楼阁、古刹、名山、江津或雄关，即可展卷赏读相关名篇与古今地理沿革。

![大清1820山川诗词舆图全图](./preview/qa_china_full_1820.jpg)

## 核心特色

- **真实 1820 清代山川与府州底座**：基于哈佛-复旦 **CHGIS v6 (1820)** 官方复原数据（已由西安 80 高斯投影精确转至 WGS-84）与 **Natural Earth 1:10m**，涵盖 **26 个清代省区与边疆辖区**（直省十八省 + 盛京/吉林/黑龙江 + 新疆/西藏/青海/内蒙古/乌里雅苏台，含福建台湾府）、**314 个清代府州区划边界**、**301 个官方清代府州治所**、**2,458 条 1820 历史水系（含京杭大运河与咸丰五年改道前的苏北黄河故道）**与 **271 个历史湖泊（含八百里古洞庭湖、鄱阳湖、太湖、青海湖等）**。
- **467 处全国府州与九大类地标 × 1,853 首历代经典诗词（373 位诗人）**：远景仅标 **147 座清代府州城**，拉近缩放至 6.0+ / 7.0+ 后渐次显露 **320 处多样地理地标**（名山峰岭 58、名寺观院 47、名楼亭阁 45、古迹园林 34、江河瀑泉 31、雄关古驿 31、古渡名桥 30、名湖海岛 27、石窟奇观 17）；点击任意清代府州还可在赏析卷中一键飞览“本府境内诗史地标”。
- **古典青绿山水 × 离线地貌与 3D 地形**：内置 Natural Earth 1:10m 离线青绿水彩地貌层（秒开零阻塞），并可选融合 AWS Open Data Terrarium 真实高程山体晕渲（免 Token），支持切换 **青绿山水 / 水墨舆图 / 现代 OSM / Esri 卫星影像**、一键开启 **3D 立体山川**、**按住 `Space` 透视现代中国地图**、**横排 / 古籍竖排阅读** 以及 **8 条主题诗路漫游**。
- **数据兼容导出**：支持一键导出兼容 `historical-map-studio` 的 `.history-map.json` 与标准 `.geojson`。

![江南湖广与1820黄河故道细部](./preview/qa_jiangnan_huguang.jpg)

## 许可与数据鸣谢

- 地图渲染引擎：MapLibre GL JS（详见 `MAPLIBRE-LICENSE.txt`）。
- 1820 清代行政区划与历史水系湖泊：CHGIS, Version 6, Fairbank Center for Chinese Studies of Harvard University and the Center for Historical Geographical Studies at Fudan University（详见 `CHGIS_V6_EULA.txt`，仅限非商业学术与文化公益展示）。
- 海岸线底图与高程瓦片：Natural Earth (Public Domain) & AWS Open Data Terrarium Elevation Tiles。
