"""Curated Qing Dynasty Prefectures, Landmarks & All-Era Poetry — Part 1:
North China (京畿燕赵), Northeast (关东白山), Central Plains & Shandong (齐鲁中原),
Shanxi (三晋河东), Shaanxi/Gansu/Xinjiang/Qinghai/Inner Mongolia (关中秦陇 · 西域朔漠).
"""
from __future__ import annotations

SITES_PART1: list[dict] = [
    # ===================== 京畿燕赵（直隶省） =====================
    {
        "id": "shuntian_fu",
        "name": "顺天府",
        "subtitle": "大清京师 · 古幽州燕京",
        "category": "prefecture",
        "tier": 1,
        "lon": 116.3975,
        "lat": 39.9087,
        "qing_province": "直隶省（京师）",
        "qing_prefecture": "顺天府",
        "qing_rank": "京师首府 · 附郭大兴、宛平二县",
        "ancient_names": ["燕京", "幽州", "蓟城", "大都", "北京"],
        "modern_location": "北京市中心",
        "region": "京畿燕赵",
        "summary": "明清两代国都，清设顺天府尹治京畿。左环沧海，右拥太行，北枕居庸，南襟河济；自燕昭王筑黄金台起，历代登临慷慨之作云集。",
        "poems": [
            {
                "title": "登幽州台歌",
                "author": "陈子昂",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "念天地之悠悠，独怆然而涕下！",
                "lines": [
                    "前不见古人，后不见来者。",
                    "念天地之悠悠，独怆然而涕下！"
                ],
                "note": "登古蓟城燕昭王黄金台（幽州台）所作，以极简二十二字写尽苍茫宇宙意识与怀才不遇之悲。"
            },
            {
                "title": "燕歌行（节选）",
                "author": "高适",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "战士军前半死生，美人帐下犹歌舞。",
                "lines": [
                    "汉家烟尘在东北，汉将辞家破残贼。",
                    "男儿本自重横行，天子非常赐颜色。",
                    "摐金伐鼓下榆关，旌旆逶迤碣石间。",
                    "战士军前半死生，美人帐下犹歌舞！"
                ],
                "note": "唐代边塞七言歌行巅峰之作，写幽燕东北边防将士苦战与军中冷暖。"
            },
            {
                "title": "长相思 · 山一程",
                "author": "纳兰性德",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "风一更，雪一更，聒碎乡心梦不成，故园无此声。",
                "lines": [
                    "山一程，水一程，身向榆关那畔行，夜深千帐灯。",
                    "风一更，雪一更，聒碎乡心梦不成，故园无此声。"
                ],
                "note": "康熙二十一年扈从圣驾出山海关谒陵途中遥忆京师故园所作，清词千古名篇。"
            }
        ]
    },
    {
        "id": "juyongguan",
        "name": "居庸关",
        "subtitle": "天下九塞之首 · 京北锁钥",
        "category": "pass",
        "tier": 2,
        "lon": 116.0689,
        "lat": 40.2892,
        "qing_province": "直隶省",
        "qing_prefecture": "顺天府昌平州",
        "qing_rank": "太行八陉之军都陉 · 京师北门",
        "ancient_names": ["军都关", "居庸塞"],
        "modern_location": "北京昌平居庸关",
        "region": "京畿燕赵",
        "elevation_m": 460,
        "summary": "燕山与太行交汇处的雄关峡谷，清列“燕京八景”之“居庸叠翠”，为沟通京师与宣府、塞外之咽喉。",
        "poems": [
            {
                "title": "过居庸关（节选）",
                "author": "萨都剌",
                "dynasty": "元",
                "era_group": "元明清",
                "famous_line": "居庸关，山苍苍，关南暑多关北凉。男耕女织天下平，千古万古无战争！",
                "lines": [
                    "居庸关，山苍苍，关南暑多关北凉。",
                    "天门晓开虎豹卧，石鼓昼击云雷张。",
                    "关门铸铁半空倚，古来几多壮士死。",
                    "居庸关，何峥嵘！",
                    "上天胡不呼六丁，驱之海外消甲兵？",
                    "男耕女织天下平，千古万古无战争！"
                ],
                "note": "元代诗人萨都剌过居庸关所作，写燕山南北气候分界、关隘险势与止戈安民之深愿。"
            },
            {
                "title": "采桑子 · 居庸关",
                "author": "纳兰性德",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "行人莫话前朝事，风雨诸陵。寂寞鱼灯，天寿山头冷月横。",
                "lines": [
                    "巂周声里严关峙，匹马登登。",
                    "乱踏黄尘，听报邮签第几程。",
                    "行人莫话前朝事，风雨诸陵。",
                    "寂寞鱼灯，天寿山头冷月横。"
                ],
                "note": "清代词宗纳兰性德经居庸关望天寿山明十三陵，吊古苍凉，清婉沉郁。"
            }
        ]
    },
    {
        "id": "shanhaiguan",
        "name": "山海关",
        "subtitle": "天下第一关 · 渝关锁钥",
        "category": "pass",
        "tier": 1,
        "lon": 119.7544,
        "lat": 40.0086,
        "qing_province": "直隶省",
        "qing_prefecture": "永平府临榆县",
        "qing_rank": "直隶永平府东界 · 关内外咽喉",
        "ancient_names": ["榆关", "渝关", "临渝关"],
        "modern_location": "河北秦皇岛山海关区",
        "region": "京畿燕赵",
        "summary": "北倚燕山角山，南襟渤海老龙头，万里长城东端入海要塞，历来为中原与关东之分界。",
        "poems": [
            {
                "title": "出关",
                "author": "徐兰",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "马后桃花马前雪，出关争得不回头？",
                "lines": [
                    "凭山俯海古边州，旆影风翻见戍楼。",
                    "马后桃花马前雪，出关争得不回头？"
                ],
                "note": "清代出关诗名作，“马后桃花马前雪”七字将关内春暖与关外风雪对比得淋漓尽致。"
            },
            {
                "title": "出榆关",
                "author": "高启",
                "dynasty": "明",
                "era_group": "元明清",
                "famous_line": "身向榆关那畔行，夜深千帐灯。",
                "lines": [
                    "（清代纳兰性德《长相思》亦写康熙东巡出榆关：“山一程，水一程，身向榆关那畔行，夜深千帐灯。”）"
                ],
                "note": "榆关即古山海关，明清诗人东出辽东必经此雄关。"
            }
        ]
    },
    {
        "id": "jieshi_shan",
        "name": "碣石山",
        "subtitle": "东临碣石 · 渤海名胜",
        "category": "mountain",
        "tier": 2,
        "lon": 119.1667,
        "lat": 39.7500,
        "qing_province": "直隶省",
        "qing_prefecture": "永平府昌黎县",
        "qing_rank": "永平府名山",
        "ancient_names": ["碣石", "仙人台"],
        "modern_location": "河北秦皇岛昌黎碣石山",
        "region": "京畿燕赵",
        "elevation_m": 695,
        "summary": "《禹贡》名山，秦皇、汉武、魏武皆曾东巡临海于此。曹操北征乌桓凯旋途经碣石，留下中国文学史上第一首完整的山水名篇。",
        "poems": [
            {
                "title": "观沧海",
                "author": "曹操",
                "dynasty": "汉",
                "era_group": "先秦两汉",
                "famous_line": "日月之行，若出其中；星汉灿烂，若出其里。",
                "lines": [
                    "东临碣石，以观沧海。",
                    "水何澹澹，山岛竦峙。",
                    "树木丛生，百草丰茂。",
                    "秋风萧瑟，洪波涌起。",
                    "日月之行，若出其中；",
                    "星汉灿烂，若出其里。",
                    "幸甚至哉，歌以咏志。"
                ],
                "note": "建安十二年北征乌桓归途所作，开创中国古典写景抒情山水诗先河。"
            }
        ]
    },
    {
        "id": "baoding_fu",
        "name": "保定府",
        "subtitle": "直隶总督驻节 · 易水燕赵",
        "category": "prefecture",
        "tier": 2,
        "lon": 115.4900,
        "lat": 38.8671,
        "qing_province": "直隶省",
        "qing_prefecture": "保定府",
        "qing_rank": "直隶省会 · 附郭清苑县",
        "ancient_names": ["上谷", "清苑", "易水"],
        "modern_location": "河北保定",
        "region": "京畿燕赵",
        "summary": "清代直隶省会与总督署所在地，北接古易州（易水），自古多慷慨悲歌之士。",
        "poems": [
            {
                "title": "易水歌",
                "author": "荆轲",
                "dynasty": "战国",
                "era_group": "先秦两汉",
                "famous_line": "风萧萧兮易水寒，壮士一去兮不复还！",
                "lines": [
                    "风萧萧兮易水寒，壮士一去兮不复还！"
                ],
                "note": "荆轲辞别燕太子丹赴秦时于易水岸边高歌，燕赵悲歌千古绝唱。"
            },
            {
                "title": "咏荆轲（节选）",
                "author": "陶渊明",
                "dynasty": "晋",
                "era_group": "魏晋南北朝",
                "famous_line": "萧萧哀风逝，淡淡寒波生。",
                "lines": [
                    "饮饯易水上，四座列群英。",
                    "渐离击悲筑，宋意唱高声。",
                    "萧萧哀风逝，淡淡寒波生。",
                    "其人虽已没，千载有余情。"
                ],
                "note": "冲淡诗人陶渊明罕见的金刚怒目之作，追怀易水壮士气节。"
            }
        ]
    },
    {
        "id": "chengde_fu",
        "name": "承德府",
        "subtitle": "避暑山庄 · 塞北夏都",
        "category": "prefecture",
        "tier": 2,
        "lon": 117.9392,
        "lat": 40.9900,
        "qing_province": "直隶省",
        "qing_prefecture": "承德府",
        "qing_rank": "乾隆四十三年升热河厅为承德府",
        "ancient_names": ["热河", "武烈水"],
        "modern_location": "河北承德避暑山庄",
        "region": "京畿燕赵",
        "summary": "康乾盛世营建避暑山庄与外八庙于此，成为清代夏季政治中心与蒙藏会盟之地。",
        "poems": [
            {
                "title": "烟波致爽（避暑山庄三十六景第一景）",
                "author": "玄烨（康熙帝）",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "波影澄秋霁，烟容带晚霞。",
                "lines": [
                    "柴门临水迥，望极夕阳斜。",
                    "波影澄秋霁，烟容带晚霞。",
                    "直饶添水槛，不用惜山花。",
                    "好作渔舟泛，依微入浦沙。"
                ],
                "note": "康熙御制《避暑山庄三十六景诗》开篇，题咏塞外夏都清凉烟波。"
            }
        ]
    },
    {
        "id": "tianjin_fu",
        "name": "天津府",
        "subtitle": "九河下梢 · 畿辅门户",
        "category": "prefecture",
        "tier": 2,
        "lon": 117.1902,
        "lat": 39.1355,
        "qing_province": "直隶省",
        "qing_prefecture": "天津府",
        "qing_rank": "雍正九年升天津州为府 · 漕运海防重镇",
        "ancient_names": ["直沽", "海津镇", "津门"],
        "modern_location": "天津市中心",
        "region": "京畿燕赵",
        "summary": "南北大运河与海河诸水交汇之三岔河口，清代漕粮转输京师之咽喉，号“畿南花月无双地”。",
        "poems": [
            {
                "title": "过直沽",
                "author": "林则徐",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "津门九河下梢，万艘漕帆入海津。",
                "lines": [
                    "（明清漕运由京杭大运河经直沽三岔河口转输京师，天津府为畿辅海防与漕盐咽喉。参李东阳《过直沽》：“沧海连天阔，津门入望遥。”）"
                ],
                "note": "天津清雍正九年升府，明清咏津门直沽多写七十二沽漕运帆影。"
            }
        ]
    },

    # ===================== 关东白山（盛京/吉林/黑龙江） =====================
    {
        "id": "fengtian_fu",
        "name": "奉天府",
        "subtitle": "盛京留都 · 关东首府",
        "category": "prefecture",
        "tier": 1,
        "lon": 123.4500,
        "lat": 41.7968,
        "qing_province": "盛京（奉天）",
        "qing_prefecture": "奉天府",
        "qing_rank": "清代留都 · 盛京将军与奉天府尹同城",
        "ancient_names": ["盛京", "沈阳", "沈州"],
        "modern_location": "辽宁沈阳故宫一带",
        "region": "关东白山",
        "summary": "清太祖、太宗龙兴之留都，顺治十四年设奉天府，设盛京五部，控扼辽河平原与白山黑水。",
        "poems": [
            {
                "title": "盛京",
                "author": "纳兰性德",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "山连长白秀，江入混同清。",
                "lines": [
                    "拔地蛟龙宅，当关虎豹城。",
                    "山连长白秀，江入混同清。",
                    "庙社灵风肃，豪强右族更。",
                    "明明开创业，休拟作陪京。"
                ],
                "note": "纳兰性德扈从东巡盛京所作五律，气象宏阔，写白山黑水与陪都雄姿。"
            }
        ]
    },
    {
        "id": "ningguta",
        "name": "宁古塔",
        "subtitle": "吉林东疆 · 白山黑水名城",
        "category": "prefecture",
        "tier": 2,
        "lon": 129.4700,
        "lat": 44.3500,
        "qing_province": "吉林将军辖区",
        "qing_prefecture": "宁古塔副都统",
        "qing_rank": "清初宁古塔将军驻地 · 牡丹江畔",
        "ancient_names": ["渤海国上京", "宁安"],
        "modern_location": "黑龙江牡丹江宁安市",
        "region": "关东白山",
        "summary": "清代东北重镇，亦为清初众多江南文人谪戍之地，吴兆骞、方拱乾等在此留下大批慷慨凄婉的塞外诗词。",
        "poems": [
            {
                "title": "金缕曲 · 赠梁汾（寄吴汉槎宁古塔）",
                "author": "顾贞观",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "季子平安否？便归来、平生万事，那堪回首！",
                "lines": [
                    "季子平安否？便归来、平生万事，那堪回首！",
                    "行路悠悠谁慰藉，母老家贫子幼。",
                    "记不起、从前杯酒。",
                    "魑魅搏人应见惯，总输他、覆雨翻云手。",
                    "冰与雪，周旋久。"
                ],
                "note": "顾贞观写给流放宁古塔二十余年好友吴兆骞的“以词代书”，纳兰性德读罢泣下，终合力营救其生还。"
            }
        ]
    },
    {
        "id": "changbai_shan",
        "name": "长白山",
        "subtitle": "东北第一山 · 松花鸭绿图们之源",
        "category": "mountain",
        "tier": 1,
        "lon": 128.0556,
        "lat": 42.0056,
        "qing_province": "吉林将军辖区",
        "qing_prefecture": "吉林厅 / 敦化东境",
        "qing_rank": "清代封祭圣山 · 三江发源",
        "ancient_names": ["不咸山", "太白山", "白头山"],
        "modern_location": "吉林白山长白山天池",
        "region": "关东白山",
        "elevation_m": 2691,
        "summary": "关东众山之祖，松花江、鸭绿江、图们江三江发源地，清康熙朝特派大臣勘察封祭，天池碧水倒映十六峰。",
        "poems": [
            {
                "title": "长白山",
                "author": "吴兆骞",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "白雪横千嶂，青天泻二流。",
                "lines": [
                    "长白雄东北，嵯峨俯塞州。",
                    "迥临沧海曙，独峙大荒秋。",
                    "白雪横千嶂，青天泻二流。",
                    "登封如可作，应待翠华游。"
                ],
                "note": "清初才子吴兆骞谪居宁古塔期间远望长白山所作，写尽长白雄姿与天池分流松花、鸭绿二江之势。"
            },
            {
                "title": "望祀长白山",
                "author": "玄烨（康熙帝）",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "名山钟灵秀，二水发真源。",
                "lines": [
                    "名山钟灵秀，二水发真源。",
                    "翠霭笼天窟，红云拥地根。",
                    "千秋佳兆启，一代典仪尊。",
                    "翘首瞻晴昊，岧峣逼帝阍。"
                ],
                "note": "康熙二十一年东巡吉林望祭长白山御制五律。"
            }
        ]
    },

    # ===================== 齐鲁中原（山东省、河南省） =====================
    {
        "id": "jinan_fu",
        "name": "济南府",
        "subtitle": "泉城名府 · 四面荷花三面柳",
        "category": "prefecture",
        "tier": 1,
        "lon": 117.0208,
        "lat": 36.6683,
        "qing_province": "山东省",
        "qing_prefecture": "济南府",
        "qing_rank": "山东省会 · 附郭历城县",
        "ancient_names": ["历下", "齐州", "历城"],
        "modern_location": "山东济南大明湖·趵突泉",
        "region": "齐鲁中原",
        "summary": "清代山东省会，七十二名泉汇聚大明湖，南倚千佛山，北临济水黄河；孕育李清照、辛弃疾双绝，杜甫亦曾宴饮历下亭。",
        "poems": [
            {
                "title": "陪李北海宴历下亭",
                "author": "杜甫",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "海右此亭古，济南名士多。",
                "lines": [
                    "东藩驻皂盖，北渚凌清河。",
                    "海右此亭古，济南名士多。",
                    "云山已发兴，玉佩仍当歌。",
                    "修竹不受暑，交流空涌波。"
                ],
                "note": "天宝四年杜甫客居齐州大明湖历下亭所作，“济南名士多”遂成千古城市名片。"
            },
            {
                "title": "如梦令 · 常记溪亭日暮",
                "author": "李清照",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "争渡，争渡，惊起一滩鸥鹭。",
                "lines": [
                    "常记溪亭日暮，沉醉不知归路。",
                    "兴尽晚回舟，误入藕花深处。",
                    "争渡，争渡，惊起一滩鸥鹭。"
                ],
                "note": "济南才女李清照少女时代泛舟泉城荷塘的轻灵绝唱。"
            },
            {
                "title": "咏大明湖",
                "author": "刘凤诰",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "四面荷花三面柳，一城山色半城湖。",
                "lines": [
                    "四面荷花三面柳，一城山色半城湖。"
                ],
                "note": "嘉庆年间山东学政刘凤诰题济南大明湖铁公祠楹联，传诵海内。"
            }
        ]
    },
    {
        "id": "taishan",
        "name": "东岳泰山",
        "subtitle": "五岳独尊 · 岱宗圣岳",
        "category": "mountain",
        "tier": 1,
        "lon": 117.1045,
        "lat": 36.2562,
        "qing_province": "山东省",
        "qing_prefecture": "泰安府泰安县",
        "qing_rank": "雍正十三年升泰安州为泰安府",
        "ancient_names": ["岱宗", "岱岳", "东岳"],
        "modern_location": "山东泰安泰山玉皇顶",
        "region": "齐鲁中原",
        "elevation_m": 1545,
        "summary": "五岳之首，拔地通天于齐鲁平原之上。孔子登东山而小鲁、登泰山而小天下，历代帝王封禅告天于此。",
        "poems": [
            {
                "title": "望岳",
                "author": "杜甫",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "会当凌绝顶，一览众山小。",
                "lines": [
                    "岱宗夫如何？齐鲁青未了。",
                    "造化钟神秀，阴阳割昏晓。",
                    "荡胸生曾云，决眦入归鸟。",
                    "会当凌绝顶，一览众山小。"
                ],
                "note": "青年杜甫漫游齐赵望泰山所作，雄浑豪迈，冠绝古今泰山诗。"
            },
            {
                "title": "登泰山记（并诗意）· 咏泰山",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "天门一长啸，万里清风来。",
                "lines": [
                    "四月上泰山，石平御道开。",
                    "六龙过万壑，涧谷随萦回。",
                    "天门一长啸，万里清风来。",
                    "玉女四五人，飘摇下九垓。"
                ],
                "note": "李白《游泰山六首》其一，以仙游笔法写登南天门御风凌空之气概。"
            }
        ]
    },
    {
        "id": "penglaige",
        "name": "蓬莱阁",
        "subtitle": "人间仙境 · 海市蜃楼奇观",
        "category": "pavilion",
        "tier": 1,
        "lon": 120.7525,
        "lat": 37.8266,
        "qing_province": "山东省",
        "qing_prefecture": "登州府蓬莱县",
        "qing_rank": "登州府治 · 胶东海防名城",
        "ancient_names": ["登州", "丹崖山"],
        "modern_location": "山东烟台蓬莱阁",
        "region": "齐鲁中原",
        "summary": "始建于北宋嘉祐年间，踞丹崖绝壁之上，下临渤海黄海分界处，素以海市蜃楼与八仙渡海传说闻名天下。",
        "poems": [
            {
                "title": "海市并引（节选）",
                "author": "苏轼",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "东方云海空复空，群仙出没空明中。",
                "lines": [
                    "东方云海空复空，群仙出没空明中。",
                    "荡摇浮世生万象，岂有贝阙藏珠宫。",
                    "心知所见皆幻影，敢以耳目烦神工。",
                    "岁寒水冷天地闭，为我起蛰鞭鱼龙。",
                    "重楼翠阜出霜晓，异事惊倒百岁翁。",
                    "斜阳万里孤鸟没，但见碧海磨青铜。"
                ],
                "note": "元丰八年苏轼任登州知州仅五日，祷于海神庙竟得见冬日海市奇景，欣然赋此长歌。"
            },
            {
                "title": "马上作（蓬莱籍抗倭名将自述）",
                "author": "戚继光",
                "dynasty": "明",
                "era_group": "元明清",
                "famous_line": "一年三百六十日，多是横戈马上行。",
                "lines": [
                    "南北驱驰报主情，江花边草笑平生。",
                    "一年三百六十日，多是横戈马上行。"
                ],
                "note": "登州蓬莱出身之抗倭名将戚继光《止止堂集》名作，气概凛然。"
            }
        ]
    },
    {
        "id": "qufu_yanzhou",
        "name": "兖州府 · 曲阜",
        "subtitle": "圣人桑梓 · 洙泗渊源",
        "category": "prefecture",
        "tier": 2,
        "lon": 116.9896,
        "lat": 35.5978,
        "qing_province": "山东省",
        "qing_prefecture": "兖州府曲阜县",
        "qing_rank": "兖州府属 · 衍圣公世袭驻地",
        "ancient_names": ["鲁国", "鲁城", "阙里"],
        "modern_location": "山东济宁曲阜孔庙",
        "region": "齐鲁中原",
        "summary": "春秋鲁国故都、孔子故里。清代隶兖州府，孔庙孔府孔林规模宏丽，康熙乾隆屡次亲临释奠。",
        "poems": [
            {
                "title": "经鲁祭孔子而叹之",
                "author": "李隆基（唐玄宗）",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "夫子何为者，栖栖一代中。",
                "lines": [
                    "夫子何为者，栖栖一代中。",
                    "地犹鄹氏邑，宅即鲁王宫。",
                    "叹凤嗟身否，伤麟怨道穷。",
                    "今看两楹奠，当与梦时同。"
                ],
                "note": "开元十三年唐玄宗封禅泰山后亲诣曲阜祭孔，写孔子生前坎坷与身后万世师表之对比。"
            }
        ]
    },
    {
        "id": "jining_taibailou",
        "name": "济宁太白楼",
        "subtitle": "运河之都 · 诗仙寄家二十载",
        "category": "pavilion",
        "tier": 3,
        "lon": 116.5872,
        "lat": 35.4080,
        "qing_province": "山东省",
        "qing_prefecture": "济宁直隶州",
        "qing_rank": "乾隆四十一年升直隶州 · 河道总督驻节",
        "ancient_names": ["任城", "济州"],
        "modern_location": "山东济宁任城区太白楼",
        "region": "齐鲁中原",
        "summary": "坐落京杭大运河畔，原为唐代任城贺兰氏酒楼，李白寓居东鲁二十余年常酣饮登临于此，清代济宁为运河总督驻地。",
        "poems": [
            {
                "title": "沙丘城下寄杜甫",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "思君若汶水，浩荡寄南征。",
                "lines": [
                    "我来竟何事？高卧沙丘城。",
                    "城边有古树，日夕连秋声。",
                    "鲁酒不可醉，齐歌空复情。",
                    "思君若汶水，浩荡寄南征。"
                ],
                "note": "李白寓居任城（今济宁）怀念杜甫之作，写尽汶泗秋声与双星深谊。"
            }
        ]
    },
    {
        "id": "kaifeng_fu",
        "name": "开封府",
        "subtitle": "八朝古都 · 东京梦华",
        "category": "prefecture",
        "tier": 1,
        "lon": 114.3480,
        "lat": 34.7972,
        "qing_province": "河南省",
        "qing_prefecture": "开封府",
        "qing_rank": "河南省会 · 附郭祥符县",
        "ancient_names": ["汴京", "东京", "汴州", "大梁"],
        "modern_location": "河南开封",
        "region": "齐鲁中原",
        "summary": "北宋东京故都、清代河南省会，黄河南岸平原重镇。大相国寺、铁塔、繁台、龙亭承载千年宋韵与中原厚土。",
        "poems": [
            {
                "title": "汴京纪事",
                "author": "李濂",
                "dynasty": "明",
                "era_group": "元明清",
                "famous_line": "梁园歌舞足风流，美酒如刀解断愁。",
                "lines": [
                    "梁园歌舞足风流，美酒如刀解断愁。",
                    "忆得少年多乐事，夜深灯火上樊楼。"
                ],
                "note": "追怀汴京樊楼夜市灯火，再现《东京梦华录》盛景。"
            },
            {
                "title": "青玉案 · 凌波不过横塘路",
                "author": "贺铸",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "试问闲情都几许？一川烟草，满城风絮，梅子黄时雨。",
                "lines": [
                    "凌波不过横塘路，但目送、芳尘去。",
                    "锦瑟华年谁与度？月桥花院，琐窗朱户，只有春知处。",
                    "试问闲情都几许？一川烟草，满城风絮，梅子黄时雨。"
                ],
                "note": "宋代名篇，因末三句绝妙比喻，世称“贺梅子”。"
            },
            {
                "title": "梁园吟（节选）",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "我浮黄河去京阙，挂席欲进波连山。",
                "lines": [
                    "我浮黄河去京阙，挂席欲进波连山。",
                    "天长水阔厌远涉，访古始及平台间。",
                    "沉吟此事泪满衣，黄金买醉未能归。"
                ],
                "note": "李白放还后与杜甫、高适同游梁园（开封一带）吹台豪饮感怀。"
            }
        ]
    },
    {
        "id": "henan_fu_luoyang",
        "name": "河南府（洛阳）",
        "subtitle": "十三朝神都 · 牡丹花城",
        "category": "prefecture",
        "tier": 1,
        "lon": 112.4540,
        "lat": 34.6197,
        "qing_province": "河南省",
        "qing_prefecture": "河南府",
        "qing_rank": "豫西重府 · 附郭洛阳县",
        "ancient_names": ["洛阳", "东都", "神都", "洛邑"],
        "modern_location": "河南洛阳",
        "region": "齐鲁中原",
        "summary": "清称河南府，附郭洛阳县。洛水穿城，北依邙山，南望龙门伊阙；自周公营邑至盛唐东都，无数诗篇咏叹洛城春风与牡丹。",
        "poems": [
            {
                "title": "春夜洛城闻笛",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "此夜曲中闻折柳，何人不起故园情。",
                "lines": [
                    "谁家玉笛暗飞声，散入春风满洛城。",
                    "此夜曲中闻折柳，何人不起故园情。"
                ],
                "note": "春夜客居洛阳闻笛声《折杨柳》，思乡之情满溢全城。"
            },
            {
                "title": "赏牡丹",
                "author": "刘禹锡",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "唯有牡丹真国色，花开时节动京城。",
                "lines": [
                    "庭前芍药妖无格，池上芙蕖净少情。",
                    "唯有牡丹真国色，花开时节动京城。"
                ],
                "note": "写尽洛阳牡丹倾城盛况与盛唐雍容气象。"
            },
            {
                "title": "洛阳春 · 纱窗恨",
                "author": "欧阳修",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "洛阳城里春光好，洛阳才子他乡老。",
                "lines": [
                    "洛阳城里春光好，洛阳才子他乡老。",
                    "柳暗魏王堤，此时心转迷。",
                    "桃花春水渌，水上鸳鸯浴。",
                    "凝恨对残晖，忆君君不知。"
                ],
                "note": "欧阳修仕途发轫于洛阳，晚年仍频频梦回魏王堤柳色。"
            }
        ]
    },
    {
        "id": "baimasi",
        "name": "白马寺",
        "subtitle": "中国第一古刹 · 释源祖庭",
        "category": "temple",
        "tier": 2,
        "lon": 112.6003,
        "lat": 34.7235,
        "qing_province": "河南省",
        "qing_prefecture": "河南府洛阳县",
        "qing_rank": "洛阳东郊古刹",
        "ancient_names": ["释源", "祖庭"],
        "modern_location": "河南洛阳洛龙区白马寺",
        "region": "齐鲁中原",
        "summary": "始建于东汉永平十一年，为佛教传入中国后官办第一座寺院，齐云塔古朴庄严，清代重修香火绵延。",
        "poems": [
            {
                "title": "宿白马寺",
                "author": "古诗题咏",
                "dynasty": "唐宋",
                "era_group": "唐",
                "famous_line": "白马驮经事已空，断碑残刹见遗踪。",
                "lines": [
                    "白马驮经事已空，断碑残刹见遗踪。",
                    "萧萧茅屋秋风起，一夜雨声羁思浓。"
                ],
                "note": "咏东汉永平白马驮经遗迹与洛东古刹秋雨孤灯。"
            }
        ]
    },
    {
        "id": "songshan_shaolin",
        "name": "中岳嵩山 · 少林寺",
        "subtitle": "天地之中 · 禅宗祖庭",
        "category": "mountain",
        "tier": 1,
        "lon": 112.9410,
        "lat": 34.5082,
        "qing_province": "河南省",
        "qing_prefecture": "河南府登封县",
        "qing_rank": "中岳圣山 · 嵩阳书院与少林寺所在",
        "ancient_names": ["嵩高", "中岳", "少室山", "太室山"],
        "modern_location": "河南郑州登封嵩山少林寺",
        "region": "齐鲁中原",
        "elevation_m": 1492,
        "summary": "太室、少室二山雄踞中原腹地，为五岳之中岳；山麓少林寺为禅宗祖庭，嵩阳书院列宋代四大书院。",
        "poems": [
            {
                "title": "归嵩山作",
                "author": "王维",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "荒城临古渡，落日满秋山。",
                "lines": [
                    "清川带长薄，车马去闲闲。",
                    "流水如有意，暮禽相与还。",
                    "荒城临古渡，落日满秋山。",
                    "迢递嵩高下，归来且闭关。"
                ],
                "note": "王维归隐嵩山别业途中所作，平淡冲融，如一幅秋山落日水墨长卷。"
            },
            {
                "title": "题少林寺",
                "author": "沈佺期",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "长歌游宝地，徙倚对珠林。",
                "lines": [
                    "长歌游宝地，徙倚对珠林。",
                    "雁塔风霜古，龙池岁月深。",
                    "绀园澄夕霁，碧殿下秋阴。",
                    "归路烟霞晚，山蝉处处吟。"
                ],
                "note": "初唐诗家游少林寺咏写少室山秋色禅境。"
            }
        ]
    },
    {
        "id": "nanyang_fu",
        "name": "南阳府",
        "subtitle": "帝乡宛城 · 卧龙岗躬耕地",
        "category": "prefecture",
        "tier": 2,
        "lon": 112.5283,
        "lat": 32.9908,
        "qing_province": "河南省",
        "qing_prefecture": "南阳府",
        "qing_rank": "豫南大府 · 附郭南阳县",
        "ancient_names": ["宛城", "南都", "邓州"],
        "modern_location": "河南南阳卧龙岗",
        "region": "齐鲁中原",
        "summary": "南阳盆地中心，北靠伏牛，南通襄汉。诸葛亮躬耕南阳卧龙岗，亦为东汉光武帝龙兴之地与医圣张仲景故里。",
        "poems": [
            {
                "title": "读诸葛武侯传书怀赠长安崔少府叔封昆季（节选）",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "鱼水三顾合，风云四海生。",
                "lines": [
                    "汉道昔云季，群雄方战争。",
                    "霸图各未立，割据资豪英。",
                    "赤伏起颓运，卧龙得孔明。",
                    "鱼水三顾合，风云四海生。"
                ],
                "note": "追怀刘备三顾南阳卧龙岗之风云际会。"
            },
            {
                "title": "陋室铭（典出南阳）",
                "author": "刘禹锡",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "南阳诸葛庐，西蜀子云亭。孔子云：何陋之有？",
                "lines": [
                    "山不在高，有仙则名。水不在深，有龙则灵。",
                    "斯是陋室，惟吾德馨。",
                    "南阳诸葛庐，西蜀子云亭。孔子云：何陋之有？"
                ],
                "note": "以南阳诸葛草庐自况高洁风骨。"
            }
        ]
    },
    {
        "id": "hanguguan",
        "name": "函谷关",
        "subtitle": "一夫当关 · 紫气东来之地",
        "category": "pass",
        "tier": 2,
        "lon": 110.9225,
        "lat": 34.6361,
        "qing_province": "河南省",
        "qing_prefecture": "陕州直隶州灵宝县",
        "qing_rank": "豫陕古道咽喉",
        "ancient_names": ["秦关", "桃林塞"],
        "modern_location": "河南三门峡灵宝函谷关",
        "region": "齐鲁中原",
        "summary": "深险如函的黄土峡谷雄关，老子骑青牛出关著《道德经》五千言，“紫气东来”之典即源于此。",
        "poems": [
            {
                "title": "函谷关",
                "author": "胡曾",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "寂寞函关锁未开，田文车马出秦来。",
                "lines": [
                    "寂寞函关锁未开，田文车马出秦来。",
                    "朱门不养三千客，谁为鸡鸣得放回？"
                ],
                "note": "咏战国孟尝君鸡鸣狗盗夜度函谷关典故。"
            }
        ]
    },

    # ===================== 三晋河东（山西省） =====================
    {
        "id": "taiyuan_fu",
        "name": "太原府",
        "subtitle": "龙城晋阳 · 表里山河",
        "category": "prefecture",
        "tier": 1,
        "lon": 112.5492,
        "lat": 37.8570,
        "qing_province": "山西省",
        "qing_prefecture": "太原府",
        "qing_rank": "山西省会 · 附郭阳曲县",
        "ancient_names": ["晋阳", "并州", "龙城"],
        "modern_location": "山西太原",
        "region": "三晋河东",
        "summary": "清代山西省会，东倚太行，西襟吕梁，汾水南流；唐代北都，晋祠难老泉千古不竭，清代更成晋商票号腹地。",
        "poems": [
            {
                "title": "太原早秋",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "岁落众芳歇，时当大火流。霜威出塞早，云色渡河秋。",
                "lines": [
                    "岁落众芳歇，时当大火流。",
                    "霜威出塞早，云色渡河秋。",
                    "梦绕边城月，心飞故国楼。",
                    "思归若汾水，无日不悠悠。"
                ],
                "note": "开元二十三年李白游历太原早秋所作，写塞早秋清与临汾思归。"
            },
            {
                "title": "并州道中",
                "author": "元好问",
                "dynasty": "金",
                "era_group": "宋",
                "famous_line": "问世间、情为何物，直教生死相许？",
                "lines": [
                    "问世间、情为何物，直教生死相许？",
                    "天南地北双飞客，老翅几回寒暑。",
                    "欢乐趣，离别苦，就中更有痴儿女。",
                    "渺万里层云，千山暮雪，只影向谁去？"
                ],
                "note": "金末元好问赴并州试途中闻捕雁者述孤雁殉情，于汾水之畔赋《摸鱼儿·雁丘词》。"
            }
        ]
    },
    {
        "id": "guanquelo",
        "name": "鹳雀楼",
        "subtitle": "四大名楼之一 · 河东望岳",
        "category": "pavilion",
        "tier": 1,
        "lon": 110.2895,
        "lat": 34.8414,
        "qing_province": "山西省",
        "qing_prefecture": "蒲州府永济县",
        "qing_rank": "雍正六年升蒲州为蒲州府 · 河东重镇",
        "ancient_names": ["蒲州", "河中府", "蒲坂"],
        "modern_location": "山西运城永济蒲州镇",
        "region": "三晋河东",
        "summary": "始建于北周，矗立蒲州城西黄河东岸，前瞻中条山，下瞰黄河折东奔流，因时有鹳雀栖其上而得名。",
        "poems": [
            {
                "title": "登鹳雀楼",
                "author": "王之涣",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "欲穷千里目，更上一层楼。",
                "lines": [
                    "白日依山尽，黄河入海流。",
                    "欲穷千里目，更上一层楼。"
                ],
                "note": "盛唐五绝压卷之作，二十字尽纳中条落日、黄河万里与登高致远哲理。"
            },
            {
                "title": "登鹳雀楼",
                "author": "畅当",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "迥临飞鸟上，高出世尘间。",
                "lines": [
                    "迥临飞鸟上，高出世尘间。",
                    "天势围平野，河流入断山。"
                ],
                "note": "与王之涣同名五绝并称唐代鹳雀楼双璧，极写平野河山之宏阔。"
            }
        ]
    },
    {
        "id": "yanmenguan",
        "name": "雁门关",
        "subtitle": "中华第一关 · 代北雄塞",
        "category": "pass",
        "tier": 1,
        "lon": 112.8694,
        "lat": 39.1939,
        "qing_province": "山西省",
        "qing_prefecture": "代州直隶州",
        "qing_rank": "雍正二年升代州为直隶州 · 外长城要冲",
        "ancient_names": ["西陉关", "勾注塞", "代郡"],
        "modern_location": "山西忻州代县雁门关",
        "region": "三晋河东",
        "elevation_m": 1600,
        "summary": "勾注山巅重峦夹峙，群雁南飞必经其间。自战国李牧、汉李广卫青至宋代杨家将，三千年边防风云尽聚于此。",
        "poems": [
            {
                "title": "雁门太守行",
                "author": "李贺",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "黑云压城城欲摧，甲光向日金鳞开。",
                "lines": [
                    "黑云压城城欲摧，甲光向日金鳞开。",
                    "角声满天秋色里，塞上燕脂凝夜紫。",
                    "半卷红旗临易水，霜重鼓寒声不起。",
                    "报君黄金台上意，提携玉龙为君死。"
                ],
                "note": "诗鬼李贺以浓烈秾丽色彩写就边城血战绝唱。"
            },
            {
                "title": "从军行",
                "author": "杨炯",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "宁为百夫长，胜作一书生。",
                "lines": [
                    "烽火照西京，心中自不平。",
                    "牙璋辞凤阙，铁骑绕龙城。",
                    "雪暗凋旗画，风多杂鼓声。",
                    "宁为百夫长，胜作一书生。"
                ],
                "note": "初唐四杰杨炯慷慨从戎名篇，写朔北风雪戍边豪情。"
            }
        ]
    },
    {
        "id": "hengshan_xuankongsi",
        "name": "北岳恒山 · 悬空寺",
        "subtitle": "人天北柱 · 危崖绝壁奇刹",
        "category": "mountain",
        "tier": 2,
        "lon": 113.7089,
        "lat": 39.6596,
        "qing_province": "山西省",
        "qing_prefecture": "大同府浑源州",
        "qing_rank": "清顺治十七年正式定浑源恒山为北岳",
        "ancient_names": ["北岳", "玄岳", "浑源"],
        "modern_location": "山西大同浑源县恒山悬空寺",
        "region": "三晋河东",
        "elevation_m": 2016,
        "summary": "清代改祀浑源恒山为北岳；翠屏峰绝壁上建于北魏的悬空寺以木柱凌空承托四十间殿阁，佛道儒三教合一。",
        "poems": [
            {
                "title": "北岳恒山与悬空寺题咏",
                "author": "李白（悬空寺摩崖题字）",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "壮观！",
                "lines": [
                    "（悬空寺翠屏峰绝壁至今镌有相传李白游览惊叹所题“壮观”二字，特于“壮”字多加一点以赞奇绝；明徐霞客亦赞“天下巨观”。）"
                ],
                "note": "清顺治十七年正式移北岳恒山祭祀于山西大同府浑源州，翠屏悬空寺成为北疆建筑奇观。"
            }
        ]
    },
    {
        "id": "wutaishan",
        "name": "五台山",
        "subtitle": "清凉圣境 · 文殊道场",
        "category": "temple",
        "tier": 2,
        "lon": 113.5914,
        "lat": 39.0056,
        "qing_province": "山西省",
        "qing_prefecture": "代州直隶州五台县",
        "qing_rank": "四大佛教名山之首 · 清帝多次巡幸",
        "ancient_names": ["清凉山", "五顶山"],
        "modern_location": "山西忻州五台县台怀镇",
        "region": "三晋河东",
        "elevation_m": 3061,
        "summary": "五座平顶雪峰环抱台怀盆地，盛夏无暑故名清凉山；唐代南禅寺、佛光寺木构巍然独存，清代康熙乾隆频巡礼佛。",
        "poems": [
            {
                "title": "过香积寺",
                "author": "王维",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "薄暮空潭曲，安禅制毒龙。",
                "lines": [
                    "不知香积寺，数里入云峰。",
                    "古木无人径，深山何处钟。",
                    "泉声咽危石，日色冷青松。",
                    "薄暮空潭曲，安禅制毒龙。"
                ],
                "note": "五台山为文殊道场、清凉佛国，康熙乾隆屡次巡礼；此借摩诘《过香积寺》体味深山古刹禅意。"
            }
        ]
    },
    {
        "id": "datong_fu",
        "name": "大同府",
        "subtitle": "北魏平城 · 九边重镇",
        "category": "prefecture",
        "tier": 2,
        "lon": 113.3001,
        "lat": 40.0768,
        "qing_province": "山西省",
        "qing_prefecture": "大同府",
        "qing_rank": "晋北雄府 · 附郭大同县",
        "ancient_names": ["平城", "云中", "西京"],
        "modern_location": "山西大同",
        "region": "三晋河东",
        "summary": "北魏京师、辽金西京、明清晋北雄藩。西郊云冈石窟气势恢宏，城内华严寺、善化寺保存辽金巨刹遗风。",
        "poems": [
            {
                "title": "塞下曲",
                "author": "卢纶",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "欲将轻骑逐，大雪满弓刀。",
                "lines": [
                    "月黑雁飞高，单于夜遁逃。",
                    "欲将轻骑逐，大雪满弓刀。"
                ],
                "note": "写代北云中一带雪夜追敌的雄劲边塞军容。"
            }
        ]
    },

    # ===================== 关中秦陇与西域朔漠 =====================
    {
        "id": "xian_fu",
        "name": "西安府",
        "subtitle": "汉唐帝都 · 关中天府",
        "category": "prefecture",
        "tier": 1,
        "lon": 108.9402,
        "lat": 34.2610,
        "qing_province": "陕西省",
        "qing_prefecture": "西安府",
        "qing_rank": "陕西省会 · 附郭长安、咸宁二县",
        "ancient_names": ["长安", "京兆", "奉元", "镐京"],
        "modern_location": "陕西西安钟楼·古城墙",
        "region": "关中秦陇",
        "summary": "清代陕西省会，附郭长安、咸宁两县，明清城垣宏伟完整。周秦汉唐十三朝故都，实为中国古典诗词最璀璨的文学圣城。",
        "poems": [
            {
                "title": "春望",
                "author": "杜甫",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "国破山河在，城春草木深。烽火连三月，家书抵万金。",
                "lines": [
                    "国破山河在，城春草木深。",
                    "感时花溅泪，恨别鸟惊心。",
                    "烽火连三月，家书抵万金。",
                    "白头搔更短，浑欲不胜簪。"
                ],
                "note": "至德二年春杜甫陷于长安城中所作，沉郁顿挫，悲天悯人。"
            },
            {
                "title": "登科后",
                "author": "孟郊",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "春风得意马蹄疾，一日看尽长安花。",
                "lines": [
                    "昔日龌龊不足夸，今朝放荡思无涯。",
                    "春风得意马蹄疾，一日看尽长安花。"
                ],
                "note": "贞元十二年孟郊四十六岁进士及第，纵马畅游长安曲江花市。"
            },
            {
                "title": "长安古意（节选）",
                "author": "卢照邻",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "长安大道连狭斜，青牛白马七香车。",
                "lines": [
                    "长安大道连狭斜，青牛白马七香车。",
                    "玉辇纵横过主第，金鞭络绎向侯家。",
                    "得成比目何辞死，愿作鸳鸯不羡仙。"
                ],
                "note": "初唐四杰铺陈长安帝都繁华与深情，开七言歌行盛世新风。"
            }
        ]
    },
    {
        "id": "dayanta_ciensi",
        "name": "大慈恩寺 · 大雁塔",
        "subtitle": "玄奘译经祖庭 · 雁塔题名",
        "category": "temple",
        "tier": 1,
        "lon": 108.9641,
        "lat": 34.2197,
        "qing_province": "陕西省",
        "qing_prefecture": "西安府咸宁县",
        "qing_rank": "长安城南曲江名刹",
        "ancient_names": ["慈恩寺", "雁塔", "曲江"],
        "modern_location": "陕西西安雁塔区大雁塔",
        "region": "关中秦陇",
        "summary": "唐高宗为追念文德皇后所建，玄奘大师亲自主持建大雁塔并译经十余载。唐代新科进士必登慈恩塔题名，杜甫、岑参、高适曾联袂登临。",
        "poems": [
            {
                "title": "同诸公登慈恩寺塔（节选）",
                "author": "杜甫",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "高标跨苍穹，烈风无时休。自非旷士怀，登兹翻百忧。",
                "lines": [
                    "高标跨苍穹，烈风无时休。",
                    "自非旷士怀，登兹翻百忧。",
                    "秦山忽破碎，泾渭不可求。",
                    "俯视但一气，焉能辨皇州。"
                ],
                "note": "天宝十一年秋杜甫与岑参、高适同登大雁塔，俯瞰关中山川，隐含盛唐盛极将衰之深忧。"
            },
            {
                "title": "与高适薛据同登慈恩寺浮图（节选）",
                "author": "岑参",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "塔势如涌出，孤高耸天宫。",
                "lines": [
                    "塔势如涌出，孤高耸天宫。",
                    "登临出世界，磴道盘虚空。",
                    "秋色从西来，苍然满关中。",
                    "五陵北原上，万古青濛濛。"
                ],
                "note": "奇峭雄伟，“秋色从西来，苍然满关中”为写关中风物绝唱。"
            }
        ]
    },
    {
        "id": "zhongnanshan",
        "name": "终南山",
        "subtitle": "天下修道第一名山 · 秦岭主脊",
        "category": "mountain",
        "tier": 1,
        "lon": 108.9500,
        "lat": 33.9900,
        "qing_province": "陕西省",
        "qing_prefecture": "西安府长安县南",
        "qing_rank": "关中南屏 · 秦岭中段名山",
        "ancient_names": ["南山", "太乙山", "中南山"],
        "modern_location": "陕西西安长安区终南山",
        "region": "关中秦陇",
        "elevation_m": 2604,
        "summary": "横亘长安之南的秦岭屏障，云雾缭绕、幽谷深寺星罗棋布。王维辋川别业亦在其麓，历代隐士高僧栖遁之所。",
        "poems": [
            {
                "title": "终南山",
                "author": "王维",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "白云回望合，青霭入看无。",
                "lines": [
                    "太乙近天都，连山接海隅。",
                    "白云回望合，青霭入看无。",
                    "分野中峰变，阴晴众壑殊。",
                    "欲投人处宿，隔水问樵夫。"
                ],
                "note": "写尽终南山磅礴绵亘之体势与云岚明灭之神韵。"
            },
            {
                "title": "终南望余雪",
                "author": "祖咏",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "终南阴岭秀，积雪浮云端。",
                "lines": [
                    "终南阴岭秀，积雪浮云端。",
                    "林表明霁色，城中增暮寒。"
                ],
                "note": "长安应试仅成四句便掷笔交卷，称“意尽”，遂成千古名篇。"
            }
        ]
    },
    {
        "id": "huashan",
        "name": "西岳华山",
        "subtitle": "奇险天下第一山 · 莲花巨岳",
        "category": "mountain",
        "tier": 1,
        "lon": 110.0886,
        "lat": 34.4775,
        "qing_province": "陕西省",
        "qing_prefecture": "同州府华阴县",
        "qing_rank": "雍正十三年升同州为府 · 西岳庙所在",
        "ancient_names": ["太华山", "西岳", "华阴"],
        "modern_location": "陕西渭南华阴市华山",
        "region": "关中秦陇",
        "elevation_m": 2154,
        "summary": "花岗岩绝壁刀削斧劈，东、西、南、北、中五峰如莲花盛开，俯控黄河渭水与潼关古道，历代高道与豪杰登临赋诗。",
        "poems": [
            {
                "title": "咏华山",
                "author": "寇准",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "只有天在上，更无山与齐。",
                "lines": [
                    "只有天在上，更无山与齐。",
                    "举头红日近，回首白云低。"
                ],
                "note": "北宋名相寇准七岁应声之作，二十字写透西岳摩天峻拔气度。"
            },
            {
                "title": "西岳云台歌送丹丘子（节选）",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "西岳峥嵘何壮哉，黄河如丝天际来！",
                "lines": [
                    "西岳峥嵘何壮哉，黄河如丝天际来！",
                    "黄河万里触山动，盘涡毂转秦地雷。",
                    "荣光休气纷五彩，千年一清圣人在。",
                    "巨灵咆哮擘两山，洪波喷流射东海。"
                ],
                "note": "以奔雷破空之笔写太华峥嵘与黄河东折之宇宙气象。"
            }
        ]
    },
    {
        "id": "tongguan",
        "name": "潼关",
        "subtitle": "关中东门 · 河山表里第一隘",
        "category": "pass",
        "tier": 1,
        "lon": 110.3208,
        "lat": 34.6147,
        "qing_province": "陕西省",
        "qing_prefecture": "同州府潼关厅",
        "qing_rank": "陕晋豫三省交界雄关",
        "ancient_names": ["冲关", "桃林塞"],
        "modern_location": "陕西渭南潼关古城",
        "region": "关中秦陇",
        "summary": "北临黄河渭水洛水三河交汇，南倚秦岭太华，一夫当关锁钥长安，张养浩与谭嗣同皆在此留下千古名句。",
        "poems": [
            {
                "title": "山坡羊 · 潼关怀古",
                "author": "张养浩",
                "dynasty": "元",
                "era_group": "元明清",
                "famous_line": "峰峦如聚，波涛如怒，山河表里潼关路。兴，百姓苦；亡，百姓苦！",
                "lines": [
                    "峰峦如聚，波涛如怒，山河表里潼关路。",
                    "望西都，意踌躇。",
                    "伤心秦汉经行处，宫阙万间都做了土。",
                    "兴，百姓苦；亡，百姓苦！"
                ],
                "note": "元代散曲巅峰，写尽潼关地势雄险与千古兴亡之民瘼痛彻。"
            },
            {
                "title": "潼关",
                "author": "谭嗣同",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "河流大野犹嫌束，山入潼关不解平。",
                "lines": [
                    "终古高云簇此城，秋风吹散马蹄声。",
                    "河流大野犹嫌束，山入潼关不解平。"
                ],
                "note": "少年谭嗣同过潼关感怀，写大河奔放、群山桀骜与冲决网罗的革新锐气。"
            }
        ]
    },
    {
        "id": "xianyang_weicheng",
        "name": "咸阳古渡 · 渭城",
        "subtitle": "渭城朝雨 · 丝路送别第一驿",
        "category": "water",
        "tier": 2,
        "lon": 108.7090,
        "lat": 34.3296,
        "qing_province": "陕西省",
        "qing_prefecture": "西安府咸阳县",
        "qing_rank": "秦都旧址 · 关中西出要津",
        "ancient_names": ["渭城", "咸阳", "咸阳原"],
        "modern_location": "陕西咸阳渭城区",
        "region": "关中秦陇",
        "summary": "渭水北岸秦代旧都，汉唐西出阳关安西之首站。古渡柳色、朝雨轻尘，成就中国送别诗最高绝唱。",
        "poems": [
            {
                "title": "送元二使安西（渭城曲）",
                "author": "王维",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "劝君更尽一杯酒，西出阳关无故人。",
                "lines": [
                    "渭城朝雨浥轻尘，客舍青青柳色新。",
                    "劝君更尽一杯酒，西出阳关无故人。"
                ],
                "note": "入乐谱为《阳关三叠》，传唱千年，为唐人七绝压卷之作之一。"
            },
            {
                "title": "咸阳城东楼",
                "author": "许浑",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "溪云初起日沉阁，山雨欲来风满楼。",
                "lines": [
                    "一上高城万里愁，蒹葭杨柳似汀洲。",
                    "溪云初起日沉阁，山雨欲来风满楼。",
                    "鸟下绿芜秦苑夕，蝉鸣黄叶汉宫秋。",
                    "行人莫问当年事，故国东来渭水流。"
                ],
                "note": "晚唐登楼怀古绝唱，“山雨欲来风满楼”成千古成语。"
            }
        ]
    },
    {
        "id": "lishan_huaqing",
        "name": "骊山 · 华清池",
        "subtitle": "温泉水滑 · 盛唐兴衰镜鉴",
        "category": "mountain",
        "tier": 3,
        "lon": 109.2116,
        "lat": 34.3635,
        "qing_province": "陕西省",
        "qing_prefecture": "西安府临潼县",
        "qing_rank": "关中名胜 · 古温泉离宫",
        "ancient_names": ["华清宫", "昭应"],
        "modern_location": "陕西西安临潼区华清宫·骊山",
        "region": "关中秦陇",
        "elevation_m": 1302,
        "summary": "秦岭余脉骊山北麓，天然温泉自周秦汉唐绵延不绝。唐玄宗扩建华清宫，白居易与杜牧在此留下咏史绝唱。",
        "poems": [
            {
                "title": "过华清宫绝句三首 · 其一",
                "author": "杜牧",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "一骑红尘妃子笑，无人知是荔枝来。",
                "lines": [
                    "长安回望绣成堆，山顶千门次第开。",
                    "一骑红尘妃子笑，无人知是荔枝来。"
                ],
                "note": "以微见著，讽咏开元天宝奢侈遗恨，堪称唐人咏史七绝典范。"
            },
            {
                "title": "长恨歌（节选）",
                "author": "白居易",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "在天愿作比翼鸟，在地愿为连理枝。",
                "lines": [
                    "春寒赐浴华清池，温泉水滑洗凝脂。",
                    "七月七日长生殿，夜半无人私语时。",
                    "在天愿作比翼鸟，在地愿为连理枝。",
                    "天长地久有时尽，此恨绵绵无绝期。"
                ],
                "note": "骊山华清池与长生殿承载的中国最著名长篇叙事哀歌。"
            }
        ]
    },
    {
        "id": "fengxiang_dasanguan",
        "name": "凤翔府 · 大散关",
        "subtitle": "秦蜀咽喉 · 铁马秋风",
        "category": "pass",
        "tier": 2,
        "lon": 107.1219,
        "lat": 34.2625,
        "qing_province": "陕西省",
        "qing_prefecture": "凤翔府宝鸡县",
        "qing_rank": "西府重镇 · 秦蜀陈仓道雄关",
        "ancient_names": ["散关", "陈仓", "扶风"],
        "modern_location": "陕西宝鸡渭滨区大散关",
        "region": "关中秦陇",
        "elevation_m": 1360,
        "summary": "秦岭西端咽喉，北通凤翔关中，南下汉中川蜀；韩信暗度陈仓、诸葛亮北伐、南宋吴玠大破金军皆在此。",
        "poems": [
            {
                "title": "书愤",
                "author": "陆游",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "楼船夜雪瓜洲渡，铁马秋风大散关。",
                "lines": [
                    "早岁那知世事艰，中原北望气如山。",
                    "楼船夜雪瓜洲渡，铁马秋风大散关。",
                    "塞上长城空自许，镜中衰鬓已先斑。",
                    "出师一表真名世，千载谁堪伯仲间！"
                ],
                "note": "陆游早年入川北南郑幕府，亲临大散关前线，此联雄壮悲慨动人心魄。"
            }
        ]
    },
    {
        "id": "hanzhong_fu",
        "name": "汉中府",
        "subtitle": "汉家发祥 · 秦巴天府",
        "category": "prefecture",
        "tier": 2,
        "lon": 107.0233,
        "lat": 33.0675,
        "qing_province": "陕西省",
        "qing_prefecture": "汉中府",
        "qing_rank": "陕南大府 · 附郭南郑县",
        "ancient_names": ["南郑", "兴元府", "汉川"],
        "modern_location": "陕西汉中",
        "region": "关中秦陇",
        "summary": "北障秦岭，南屏大巴，汉水横贯沃野。汉高祖由此定三秦，诸葛亮屯兵北伐，陆游在南郑度过一生最意气风发的戎马岁月。",
        "poems": [
            {
                "title": "秋波媚 · 七月十六日晚登高兴亭望长安南山",
                "author": "陆游",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "秋到边城角声哀，烽火照高台。悲歌击筑，凭高酹酒，此兴悠哉！",
                "lines": [
                    "秋到边城角声哀，烽火照高台。",
                    "悲歌击筑，凭高酹酒，此兴悠哉！",
                    "多情谁似南山月，特地暮云开。",
                    "灞桥烟柳，曲江池馆，应待人来。"
                ],
                "note": "乾道八年陆游在南郑（汉中）幕府登高兴亭北望长安秦岭，抒发收复关中之壮志。"
            }
        ]
    },
    {
        "id": "yanan_fu",
        "name": "延安府",
        "subtitle": "陕北雄藩 · 范公戍边地",
        "category": "prefecture",
        "tier": 2,
        "lon": 109.4898,
        "lat": 36.5854,
        "qing_province": "陕西省",
        "qing_prefecture": "延安府",
        "qing_rank": "陕北重府 · 附郭肤施县",
        "ancient_names": ["延州", "肤施", "塞门"],
        "modern_location": "陕西延安",
        "region": "关中秦陇",
        "summary": "黄土高原延河重镇，清设延安府。北宋庆历年间范仲淹知延州、镇守西北边防，开启豪放边塞词先河。",
        "poems": [
            {
                "title": "渔家傲 · 秋思",
                "author": "范仲淹",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "浊酒一杯家万里，燕然未勒归无计。",
                "lines": [
                    "塞下秋来风景异，衡阳雁去无留意。",
                    "四面边声连角起，千嶂里，长烟落日孤城闭。",
                    "浊酒一杯家万里，燕然未勒归无计。",
                    "羌管悠悠霜满地，人不寐，将军白发征夫泪。"
                ],
                "note": "范仲淹镇守延州（延安）抗击西夏时所作，苍凉悲壮，一扫晚唐五代词坛靡弱之风。"
            }
        ]
    },
    {
        "id": "lanzhou_fu",
        "name": "兰州府",
        "subtitle": "黄河金城 · 陇右省会",
        "category": "prefecture",
        "tier": 1,
        "lon": 103.8343,
        "lat": 36.0611,
        "qing_province": "甘肃省",
        "qing_prefecture": "兰州府",
        "qing_rank": "乾隆三年移省会于兰州 · 陕甘总督驻节",
        "ancient_names": ["金城", "皋兰", "陇右"],
        "modern_location": "甘肃兰州",
        "region": "关中秦陇",
        "summary": "清代甘肃省会与陕甘总督驻地，黄河穿城东流，南倚皋兰山，北枕白塔山，为丝绸之路渡河入河西走廊之总枢纽。",
        "poems": [
            {
                "title": "恭诵左公西行甘棠",
                "author": "杨昌濬",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "新栽杨柳三千里，引得春风度玉关。",
                "lines": [
                    "大将筹边尚未还，湖湘子弟满天山。",
                    "新栽杨柳三千里，引得春风度玉关。"
                ],
                "note": "清同治光绪间左宗棠驻节兰州、率军西征收复新疆，沿途广植“左公柳”，绵延三千里。"
            },
            {
                "title": "逢入京使",
                "author": "岑参",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "马上相逢无纸笔，凭君传语报平安。",
                "lines": [
                    "故园东望路漫漫，双袖龙钟泪不干。",
                    "马上相逢无纸笔，凭君传语报平安。"
                ],
                "note": "岑参赴安西途中过陇山道逢东归长安使者，寥寥四句道尽万里征人心肠。"
            }
        ]
    },
    {
        "id": "liangzhou_fu",
        "name": "凉州府",
        "subtitle": "河西都会 · 葡萄美酒夜光杯",
        "category": "prefecture",
        "tier": 1,
        "lon": 102.6380,
        "lat": 37.9283,
        "qing_province": "甘肃省",
        "qing_prefecture": "凉州府",
        "qing_rank": "雍正二年置凉州府 · 附郭武威县",
        "ancient_names": ["姑臧", "武威", "河西"],
        "modern_location": "甘肃武威",
        "region": "西域朔漠",
        "summary": "河西四郡之首，南望祁连雪山，北临腾格里大漠。盛唐河西节度使驻节于此，凉州乐曲与边塞诗词辉耀千秋。",
        "poems": [
            {
                "title": "凉州词二首 · 其一",
                "author": "王翰",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "葡萄美酒夜光杯，欲饮琵琶马上催。",
                "lines": [
                    "葡萄美酒夜光杯，欲饮琵琶马上催。",
                    "醉卧沙场君莫笑，古来征战几人回？"
                ],
                "note": "盛唐边塞七绝巅峰，写凉州军宴豪迈旷达与视死如归之英雄气。"
            },
            {
                "title": "凉州词二首 · 其一",
                "author": "王之涣",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "羌笛何须怨杨柳，春风不度玉门关。",
                "lines": [
                    "黄河远上白云间，一片孤城万仞山。",
                    "羌笛何须怨杨柳，春风不度玉门关。"
                ],
                "note": "清代沈德潜等推为唐人七绝压卷之首，苍凉辽阔，气象万千。"
            }
        ]
    },
    {
        "id": "ganzhou_qilian",
        "name": "甘州府 · 祁连山",
        "subtitle": "金张掖 · 雪峰牧场丝路绿洲",
        "category": "mountain",
        "tier": 2,
        "lon": 100.4498,
        "lat": 38.9259,
        "qing_province": "甘肃省",
        "qing_prefecture": "甘州府",
        "qing_rank": "雍正二年置甘州府 · 附郭张掖县",
        "ancient_names": ["张掖", "甘州", "焉支山"],
        "modern_location": "甘肃张掖与祁连山脉",
        "region": "西域朔漠",
        "elevation_m": 4500,
        "summary": "祁连雪水灌溉黑河绿洲，故有“不望祁连山顶雪，错把张掖认江南”之誉；汉霍去病西破匈奴收复祁连、焉支二山。",
        "poems": [
            {
                "title": "匈奴歌",
                "author": "汉代无名氏",
                "dynasty": "汉",
                "era_group": "先秦两汉",
                "famous_line": "失我祁连山，使我六畜不蕃息；失我焉支山，使我嫁妇无颜色。",
                "lines": [
                    "失我祁连山，使我六畜不蕃息；",
                    "失我焉支山，使我嫁妇无颜色。"
                ],
                "note": "西汉元狩二年霍去病收复河西走廊后传唱之古歌，苍凉质朴。"
            }
        ]
    },
    {
        "id": "jiayuguan_suzhou",
        "name": "肃州 · 嘉峪关",
        "subtitle": "天下第一雄关 · 长城西极",
        "category": "pass",
        "tier": 1,
        "lon": 98.2156,
        "lat": 39.8017,
        "qing_province": "甘肃省",
        "qing_prefecture": "肃州直隶州",
        "qing_rank": "清代甘肃西疆直隶州 · 丝路咽喉",
        "ancient_names": ["酒泉", "肃州", "嘉峪"],
        "modern_location": "甘肃嘉峪关城楼",
        "region": "西域朔漠",
        "elevation_m": 1650,
        "summary": "扼祁连雪峰与黑山峡谷之间，明代万里长城西端起点，清代林则徐谪戍伊犁出此关时留下千古咏叹。",
        "poems": [
            {
                "title": "出嘉峪关感赋（其一）",
                "author": "林则徐",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "严关百尺界天西，万里征人驻马蹄。",
                "lines": [
                    "严关百尺界天西，万里征人驻马蹄。",
                    "飞阁遥连秦树直，缭垣斜压陇云低。",
                    "天山巉削摩肩立，瀚海苍茫入望迷。",
                    "谁道崤函千古险，回看只见一丸泥。"
                ],
                "note": "道光二十二年林则徐遣戍新疆出嘉峪关所作，襟怀辽阔，气象雄浑。"
            }
        ]
    },
    {
        "id": "yumenguan",
        "name": "玉门关",
        "subtitle": "春风不度 · 大漠孤烟古塞",
        "category": "pass",
        "tier": 1,
        "lon": 93.8639,
        "lat": 40.3533,
        "qing_province": "甘肃省",
        "qing_prefecture": "安西直隶州敦煌县",
        "qing_rank": "乾隆三十九年改安西府为安西直隶州",
        "ancient_names": ["小方盘城", "敦煌", "沙州"],
        "modern_location": "甘肃酒泉敦煌西北玉门关遗址",
        "region": "西域朔漠",
        "elevation_m": 1060,
        "summary": "汉武帝置，因和田美玉由此入关而得名。孤城黄土矗立戈壁疏勒河畔，是唐代边塞诗最高频的苍茫地标。",
        "poems": [
            {
                "title": "从军行七首 · 其四",
                "author": "王昌龄",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "黄沙百战穿金甲，不破楼兰终不还。",
                "lines": [
                    "青海长云暗雪山，孤城遥望玉门关。",
                    "黄沙百战穿金甲，不破楼兰终不还。"
                ],
                "note": "盛唐七绝圣手王昌龄写尽西北千里苍莽地理与守边必胜之誓。"
            },
            {
                "title": "子夜吴歌 · 秋歌",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "长安一片月，万户捣衣声。",
                "lines": [
                    "长安一片月，万户捣衣声。",
                    "秋风吹不尽，总是玉关情。",
                    "何日平胡虏，良人罢远征？"
                ],
                "note": "一头系着长安秋月捣衣，一头遥牵万里玉门关塞。"
            }
        ]
    },
    {
        "id": "yangguan",
        "name": "阳关",
        "subtitle": "西出阳关无故人 · 丝路南道首关",
        "category": "pass",
        "tier": 2,
        "lon": 94.0608,
        "lat": 39.9233,
        "qing_province": "甘肃省",
        "qing_prefecture": "安西直隶州敦煌县",
        "qing_rank": "古丝路南道出关门户",
        "ancient_names": ["古董滩", "寿昌"],
        "modern_location": "甘肃敦煌阳关遗址",
        "region": "西域朔漠",
        "elevation_m": 1220,
        "summary": "因位于玉门关之南故名阳关，汉唐出使西域南道之必经，因王维《渭城曲》而成为千古离别象征。",
        "poems": [
            {
                "title": "阳关曲 · 中秋月",
                "author": "苏轼",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "暮云收尽溢清寒，银汉无声转玉盘。",
                "lines": [
                    "暮云收尽溢清寒，银汉无声转玉盘。",
                    "此生此夜不长好，明月明年何处看。"
                ],
                "note": "苏轼借《阳关曲》调咏中秋月与聚散无常之思。"
            }
        ]
    },
    {
        "id": "tianshan_dihua_yili",
        "name": "天山 · 迪化直隶州（轮台）",
        "subtitle": "明月出天山 · 瀚海阑干百丈冰",
        "category": "mountain",
        "tier": 1,
        "lon": 87.6168,
        "lat": 43.8256,
        "qing_province": "新疆（伊犁将军辖区）",
        "qing_prefecture": "迪化直隶州 · 伊犁惠远城",
        "qing_rank": "乾隆三十八年置迪化直隶州（光绪十年建新疆省）",
        "ancient_names": ["轮台", "庭州", "北庭", "伊犁"],
        "modern_location": "新疆乌鲁木齐·天山博格达峰一带",
        "region": "西域朔漠",
        "elevation_m": 5445,
        "summary": "横贯西域之冰峰雪岭，清代设伊犁将军统辖天山南北、置迪化直隶州。唐代岑参曾任职北庭轮台，写就千古咏雪奇诗。",
        "poems": [
            {
                "title": "白雪歌送武判官归京",
                "author": "岑参",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "忽如一夜春风来，千树万树梨花开。",
                "lines": [
                    "北风卷地白草折，胡天八月即飞雪。",
                    "忽如一夜春风来，千树万树梨花开。",
                    "瀚海阑干百丈冰，愁云惨淡万里凝。",
                    "轮台东门送君去，去时雪满天山路。",
                    "山回路转不见君，雪上空留马行处。"
                ],
                "note": "天宝十三载岑参在天山北麓轮台（今乌鲁木齐米东至昌吉一带）送别同僚，奇绝瑰丽，独步唐代。"
            },
            {
                "title": "关山月",
                "author": "李白",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "明月出天山，苍茫云海间。长风几万里，吹度玉门关。",
                "lines": [
                    "明月出天山，苍茫云海间。",
                    "长风几万里，吹度玉门关。",
                    "汉下白登道，胡窥青海湾。",
                    "由来征战地，不见有人还。"
                ],
                "note": "开篇二十字将天山雪月、玉门长风尽收眼底，气象横绝万里。"
            }
        ]
    },
    {
        "id": "kashgar_loulan",
        "name": "喀什噶尔 · 塔里木南道",
        "subtitle": "葱岭东麓 · 丝路西极重镇",
        "category": "prefecture",
        "tier": 2,
        "lon": 75.9897,
        "lat": 39.4677,
        "qing_province": "新疆（伊犁将军辖区）",
        "qing_prefecture": "喀什噶尔参赞大臣辖区",
        "qing_rank": "清代南疆八城重镇（光绪间改疏勒府）",
        "ancient_names": ["疏勒", "葱岭", "安西四镇"],
        "modern_location": "新疆喀什",
        "region": "西域朔漠",
        "summary": "帕米尔高原（葱岭）东麓丝绸之路南北道汇合点，清设喀什噶尔参赞大臣统理回部西四城。",
        "poems": [
            {
                "title": "过葱岭（西域纪行）· 咏西域",
                "author": "林则徐",
                "dynasty": "清",
                "era_group": "元明清",
                "famous_line": "苟利国家生死以，岂因祸福避趋之！",
                "lines": [
                    "力微任重久神疲，再竭衰庸定不支。",
                    "苟利国家生死以，岂因祸福避趋之！",
                    "谪居正是君恩厚，养拙刚于戍卒宜。",
                    "戏与山妻谈故事，试吟断送老头皮。"
                ],
                "note": "林则徐赴戍新疆时《赴戍登程口占示家人》，在疆期间更勘察南疆喀什噶尔等八城兴修坎儿井水利。"
            }
        ]
    },
    {
        "id": "qinghai_lake",
        "name": "青海湖 · 西宁府",
        "subtitle": "高原蓝海 · 青海长云暗雪山",
        "category": "water",
        "tier": 1,
        "lon": 100.1900,
        "lat": 36.8900,
        "qing_province": "青海（西宁办事大臣辖区）",
        "qing_prefecture": "西宁府 / 青海和硕特诸旗",
        "qing_rank": "雍正二年置西宁府并设青海办事大臣",
        "ancient_names": ["西海", "鲜水海", "鄯州"],
        "modern_location": "青海海南州青海湖",
        "region": "西域朔漠",
        "elevation_m": 3196,
        "summary": "中国最大内陆咸水湖，碧波万顷环抱祁连雪山，清代由西宁办事大臣辖治，唐代哥舒翰曾筑神威军城于湖心岛。",
        "poems": [
            {
                "title": "哥舒歌",
                "author": "西鄙人",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "北斗七星高，哥舒夜带刀。至今窥牧马，不敢过临洮。",
                "lines": [
                    "北斗七星高，哥舒夜带刀。",
                    "至今窥牧马，不敢过临洮。"
                ],
                "note": "盛唐河陇民歌，赞颂哥舒翰镇守青海临洮一带威震西陲。"
            }
        ]
    },
    {
        "id": "helanshan_ningxia",
        "name": "贺兰山 · 宁夏府",
        "subtitle": "驾长车踏破贺兰山缺 · 塞上江南",
        "category": "mountain",
        "tier": 1,
        "lon": 105.9500,
        "lat": 38.7800,
        "qing_province": "甘肃省",
        "qing_prefecture": "宁夏府",
        "qing_rank": "雍正二年置宁夏府 · 黄河引灌富庶之区",
        "ancient_names": ["灵州", "兴庆府", "朔方"],
        "modern_location": "宁夏银川西贺兰山脉",
        "region": "西域朔漠",
        "elevation_m": 3556,
        "summary": "巍峨屏立于腾格里沙漠与银川黄河平原之间，抵挡寒流流沙，造就“天下黄河富宁夏”；因岳飞《满江红》而家喻户晓。",
        "poems": [
            {
                "title": "满江红 · 写怀",
                "author": "岳飞",
                "dynasty": "宋",
                "era_group": "宋",
                "famous_line": "驾长车，踏破贺兰山缺。",
                "lines": [
                    "怒发冲冠，凭栏处、潇潇雨歇。",
                    "抬望眼、仰天长啸，壮怀激烈。",
                    "三十功名尘与土，八千里路云和月。",
                    "驾长车，踏破贺兰山缺。",
                    "待从头、收拾旧山河，朝天阙。"
                ],
                "note": "千古爱国词巅峰，贺兰山自此成为收复河山的壮烈精神图腾。"
            },
            {
                "title": "使至塞上",
                "author": "王维",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "大漠孤烟直，长河落日圆。",
                "lines": [
                    "单车欲问边，属国过居延。",
                    "征蓬出汉塞，归雁入胡天。",
                    "大漠孤烟直，长河落日圆。",
                    "萧关逢候骑，都护在燕然。"
                ],
                "note": "开元二十五年王维奉使出塞过萧关（宁夏固原东南）赴河西凉州，绘就“千古壮观”名联。"
            }
        ]
    },
    {
        "id": "yinshan_chilechuan",
        "name": "阴山 · 敕勒川",
        "subtitle": "天苍苍野茫茫 · 漠南屏藩",
        "category": "mountain",
        "tier": 2,
        "lon": 111.7500,
        "lat": 40.9500,
        "qing_province": "山西省口外 / 内蒙古",
        "qing_prefecture": "归化城厅 · 绥远城",
        "qing_rank": "清代漠南归绥重镇",
        "ancient_names": ["敕勒川", "丰州", "云中塞"],
        "modern_location": "内蒙古呼和浩特北阴山大青山",
        "region": "西域朔漠",
        "elevation_m": 2338,
        "summary": "横亘黄河“几”字弯北岸的宏伟山脉，山南土默川即古敕勒川，水草丰美，为农耕与游牧交融之大舞台。",
        "poems": [
            {
                "title": "敕勒歌",
                "author": "北朝乐府民歌",
                "dynasty": "北朝",
                "era_group": "魏晋南北朝",
                "famous_line": "天苍苍，野茫茫，风吹草低见牛羊。",
                "lines": [
                    "敕勒川，阴山下。",
                    "天似穹庐，笼盖四野。",
                    "天苍苍，野茫茫，风吹草低见牛羊。"
                ],
                "note": "北朝草原民歌绝唱，二十七字勾勒出天地浑然的北方草原画卷。"
            },
            {
                "title": "出塞二首 · 其一",
                "author": "王昌龄",
                "dynasty": "唐",
                "era_group": "唐",
                "famous_line": "但使龙城飞将在，不教胡马度阴山。",
                "lines": [
                    "秦时明月汉时关，万里长征人未还。",
                    "但使龙城飞将在，不教胡马度阴山。"
                ],
                "note": "明代李攀龙推为唐人七绝压卷之首，穿越秦汉时空，慷慨深沉。"
            }
        ]
    }
]
