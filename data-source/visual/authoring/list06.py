from visual_dsl import *  # noqa: F401,F403

W("v000251", [
    O("cell", [
        m("jail", "jail", (0, 0, 0), "gaol = jail 监狱", "be sent to gaol 被送进监狱。"),
        m("guard", "person", (1.8, 0, 0.8), "jailer 看守", "看守监狱的人。", color="#1d3557"),
    ], [b(None), b("jail", "pulse", "gaol → 现代写作 jail")]),
    H("spell", [("gaol", "/dʒeɪl/", "监狱（英式旧拼写）"), ("jail", "/dʒeɪl/", "监狱（现代常用）")], True, "拼写不同，读法相同。"),
    F("rel", "w|gaol / jail|监狱; er|jailer|看守; im|imprisonment|监禁", "w>er|+er 人; w>im|相关"),
], [(0, "cell", 0), (1, "spell", 0), (2, "rel", 2), (3, "spell", 0), (4, "cell", 1)], emblem="jail",
    d=[("jailer", "看守")])

W("v000252", [
    P(),
    F("fam", "w|sin|罪（道德/宗教）; er|sinner|罪人; ful|sinful|有罪的; cr|crime|法律上的犯罪", "w>er|+ner 人; w>ful|+ful; w>cr|对比"),
    O("judge", [
        m("scales", "justice", (1.2, 0, -0.4), "法庭认定 crime", "法律上的犯罪由法庭认定。"),
        m("heart", "heart", (-1.2, 0, 0), "道德评价 sin", "sin：道德或宗教意义上的过错。", s=0.7),
    ], [b(None), b("heart", "pulse", "道德评价 vs 法庭认定")]),
], [(0, "senses", 0), (1, "judge", 1), (2, "fam", 3), (3, "judge", 1), (4, "senses", 0)], emblem="heart",
    d=[("sinner", "罪人"), ("sinful", "有罪的")])

W("v000253", [
    P(),
    O("judge", [
        m("heart", "heart", (0, 0, 0), "sin against", "违背；得罪……", alarm=True),
    ], [b(None), b("heart", "shake", "sin against 违背；得罪……")]),
], [(0, "senses", 0), (1, "judge", 1)], emblem="heart", intro=("judge", 0))

W("v000254", [
    O("belt", [
        m("belt", "belt", (0, 0, 0), "belt buckle 皮带扣", "把带子固定住的扣。", s=1.3),
    ], [b(None), b("belt", "fasten", "扣紧：动词 buckle")]),
    P(),
    O("bend", [
        m("girder", "girder", (0, 0, 0), "承压变形", "动词：承压后屈服、变形。"),
    ], [b(None), b("girder", "squash", "buckle 弯曲变形")]),
    F("ph", "w|buckle|扣环；扣紧; un|unbuckle|解开搭扣; belt|belt buckle|皮带扣", "w>un|un- 反向; w>belt|搭配"),
], [(0, "belt", 0), (1, "belt", 0), (2, "belt", 1), (3, "bend", 1), (4, "ph", 2), (5, "senses", 1), (6, "belt", 0)], emblem="belt")

W("v000255", [
    P(),
    A("press", "burden", title="buckle under pressure 在压力下屈服", load="压力", who="承压者"),
], [(0, "senses", 0), (1, "press", 1)], emblem="belt", intro=("press", 0))

W("v000256", [
    O("stage", [
        m("stage", "stage", (0, 0, -0.8), "戏台", "服装体现角色、时代。"),
        m("actor", "person", (-0.8, 0, -0.6), "戏服", "舞台角色的服装。", color="#7b2cbf", hair="#222", long=True),
        m("folk", "person", (0.9, 0, -0.6), "traditional costume", "节庆民族服装。", color="#d62828", hair="#4a2c1a"),
    ], [b(None), b(None, "spin", "角色 · 时代 · 文化")]),
    F("ph", "w|costume|服装；戏服; des|costume designer|服装设计师; par|costume party|化装聚会; cl|clothes|一般衣服（对比）", "w>des|职业; w>par|聚会; w>cl|对比"),
], [(0, "stage", 0), (1, "stage", 1), (2, "ph", 2), (3, "ph", 3), (4, "stage", 1)], emblem="stage")

W("v000257", [
    O("view", [
        m("sun", "sun", (0, 1.2, -3), "晚霞", "绝美景色。"),
        m("mtn", "mountain", (0, 0, -2.4), "", "远山。", s=0.8),
        m("p", "person", (0, 0, 1.2), "行人停下", "只能说一声太美了。", r=3.14),
    ], [b(None), b("p", "tilt", "gorgeous view 绝美景色")], sky="#f4a261", ground="#6d597a"),
    F("rel", "w|gorgeous|华丽的；极漂亮的; ly|gorgeously|漂亮地; st|stunning|很惊艳的", "w>ly|+ly; w>st|近义"),
], [(0, "view", 0), (1, "view", 0), (2, "rel", 2), (3, "view", 1), (4, "view", 1)], emblem="sun",
    d=[("gorgeously", "漂亮地")])

W("v000258", [
    O("gowns", [
        m("eve", "gown", (-1.6, 0, 0), "evening gown 晚礼服", "晚会穿的礼服。", color="#9d0208"),
        m("grad", "gown", (0, 0, 0), "graduation gown 毕业袍", "毕业典礼的长袍。", color="#1d1d1d"),
        m("hosp", "gown", (1.6, 0, 0), "hospital gown 病号服", "医院里的长袍。", color="#a8dadc"),
    ], [b(None), b(None, "pulse", "场合和样式非常不同")]),
], [(0, "gowns", 0), (1, "gowns", 0), (2, "gowns", 1), (3, "gowns", 1), (4, "gowns", 0)], emblem="gown")

W("v000259", [
    O("two", [
        m("us", "pants", (-1.1, 0, 0), "美式 pants = 长裤", "美式：长裤。", color="#264653"),
        m("uk", "pants", (1.1, 0, 0), "英式 pants = 内裤", "英式：内裤；长裤常说 trousers。", s=0.6, short=True, color="#e9c46a"),
    ], [b(None), b("us", "pulse", "美式：长裤"), b("uk", "pulse", "英式：内裤")]),
    F("n", "w|pants|常用复数; tr|trousers|英式：长裤; pair|a pair of pants|一条裤子", "w>tr|英式说法; w>pair|计数方式"),
], [(0, "two", 0), (1, "n", 0), (2, "two", 1), (3, "n", 1), (4, "n", 2), (5, "two", 2), (6, "n", 2)], emblem="pants")

W("v000260", [
    O("rag", [
        m("rag", "rag", (0, 0, 0), "cleaning rag 抹布", "旧棉衫剪下的一角。"),
        m("shirt", "shirt", (-1.6, 0, -0.4), "旧棉衫", "剪下来做擦拭用布。", s=0.7),
    ], [b(None), b("rag", "slide", "变成擦拭用布")]),
    F("fam", "w|rag|破布；抹布; s|rags|破衣烂衫; ed|ragged|破旧的；参差的", "w>s|复数; w>ed|+ged"),
], [(0, "rag", 0), (1, "rag", 0), (2, "fam", 2), (3, "rag", 1), (4, "rag", 1)], emblem="rag",
    d=[("rags", "破衣烂衫"), ("ragged", "破旧的；参差的")])

W("v000261", [
    O("gift", [
        m("box", "giftbox", (-1.2, 0, 0), "tie with a ribbon", "礼盒上的丝带。"),
        m("rib", "ribbon", (1.2, 0, 0), "ribbon cutting 剪彩", "开幕剪彩的带子。"),
    ], [b(None), b("box", "pulse", "狭长柔软的带子"), b("rib", "cut", "ribbon cutting 剪彩仪式")]),
    F("ph", "w|ribbon|丝带; bow|ribbon bow|丝带结; cut|ribbon cutting|剪彩仪式", "w>bow|扎结; w>cut|仪式"),
], [(0, "gift", 1), (1, "gift", 1), (2, "ph", 2), (3, "gift", 2), (4, "gift", 1)], emblem="giftbox")

W("v000262", [
    O("shirt", [
        m("shirt", "shirt", (-1, 0, 0), "long sleeve 长袖", "胳膊穿入衣袖。"),
        m("vest", "shirt", (1.2, 0, 0), "sleeveless 无袖的", "没有袖子。", sleeveless=True, color="#e76f51"),
    ], [b(None), b("shirt", "pulse", "袖子 · 套子"), b("vest", "pulse", "sleeveless · long-sleeved")]),
    F("fam", "w|sleeve|袖子；套; less|sleeveless|无袖的; long|long-sleeved|长袖的", "w>less|+less; w>long|合成"),
], [(0, "shirt", 0), (1, "shirt", 1), (2, "fam", 2), (3, "shirt", 2), (4, "shirt", 1)], emblem="shirt")

W("v000263", [
    O("stain", [
        m("shirt", "shirt", (-1, 0, 0), "stain 污渍", "颜色留下的痕迹。", stain=True),
        m("glass", "window", (1.4, 0, -0.6), "stained glass 彩色玻璃", "有意着色。", s=0.6, stained=True),
    ], [b(None), b("shirt", "pulse", "意外弄脏"), b("glass", "pulse", "有意着色")]),
    P(),
    F("ph", "w|stain|污渍；弄脏；染色; rem|stain remover|去污剂; gl|stained glass|彩色玻璃", "w>rem|去除; w>gl|着色"),
], [(0, "stain", 0), (1, "stain", 1), (2, "senses", 1), (3, "ph", 2), (4, "stain", 2), (5, "stain", 1)], emblem="shirt")

W("v000264", [
    P(),
    O("fabric", [
        m("shirt", "shirt", (0, 0, 0), "stain the fabric", "把布料染色 / 弄脏。", s=1.3, stain=True),
    ], [b(None), b("shirt", "pulse", "stain the fabric 把布料染色/弄脏")]),
], [(0, "senses", 0), (1, "fabric", 1)], emblem="shirt", intro=("fabric", 0))

W("v000265", [
    O("fire", [
        m("hearth", "stocking", (0, 0, 0), "a pair of stockings", "壁炉旁挂着的圣诞袜。"),
    ], [b(None), b("hearth", "pulse", "stocking filler 圣诞袜小礼物")]),
    R("rel", "stocking", "长袜", contrast=[("sock", "较短的袜子")], related=[("stocking filler", "英式：圣诞袜小礼物"), ("stocking stuffer", "美式")]),
], [(0, "rel", 0), (2, "fire", 1)], emblem="stocking")

W("v000266", [
    O("shirt", [
        m("shirt", "shirt", (0, 0, 0), "striped shirt 条纹衬衫", "一条条明显的带状颜色。", s=1.3, stripes=True),
    ], [b(None), b("shirt", "spin", "反复出现的细线")]),
    F("fam", "w|stripe|条纹; ed|striped|有条纹的; pin|pinstripe|细条纹; strip|strip|长条（另一个词）", "w>ed|+d; w>pin|合成; w>strip|拼写区分"),
], [(0, "shirt", 0), (1, "shirt", 1), (2, "fam", 3), (3, "shirt", 1), (4, "shirt", 0)], emblem="shirt")

W("v000267", [
    O("bow", [
        m("p", "person", (0, 0, 0), "humble 谦逊的", "不居高自傲。", color="#6c757d"),
        m("hut", "house", (-2, 0, -1), "humble beginnings", "出身普通、条件不高。", s=0.5),
    ], [b(None), b("p", "tilt", "放低姿态")]),
    F("fam", "w|humble|谦逊的；普通的; ity|humility|谦逊; ly|humbly|谦逊地", "w>ity|名词; w>ly|副词"),
    P(),
], [(0, "bow", 0), (1, "bow", 1), (2, "fam", 2), (3, "senses", 1), (4, "bow", 1)], emblem="house",
    d=[("humility", "谦逊"), ("humbly", "谦逊地")])

W("v000268", [
    P(),
    O("mtn", [
        m("mtn", "mountain", (0, 0, -1), "壮阔的山", "be humbled by：因……而感到谦卑。", s=1.2),
        m("p", "person", (0, 0, 1.6), "渺小的人", "在壮阔面前放低姿态。", s=0.6, r=3.14),
    ], [b(None), b("p", "tilt", "be humbled by 因……而感到谦卑")]),
], [(0, "senses", 0), (1, "mtn", 1)], emblem="mountain", intro=("mtn", 0))

W("v000269", [
    O("photo", [
        m("frame", "frame", (-0.8, 0, 0), "旧照片", "把旧照片小心收好。"),
        m("chest", "chest", (1.2, 0, 0), "珍藏", "cherish：珍爱并用心保留。", s=0.7),
    ], [b(None), b("chest", "open", "cherish a memory 珍惜回忆")]),
    F("rel", "w|cherish|珍爱；珍惜; ed|cherished|珍视的; tr|treasure|珍爱（动词）", "w>ed|+ed; w>tr|近义"),
], [(0, "photo", 0), (1, "rel", 2), (2, "photo", 1), (3, "photo", 1)], emblem="frame",
    d=[("cherished", "珍视的")])

W("v000270", [
    O("touch", [
        m("rock", "sandpile", (-1, 0, 0), "rough surface", "表面不平。", color="#8d7b68"),
        m("smooth", "ball", (1.2, 0, 0), "smooth 光滑", "对比：光滑的表面。", s=2.4, color="#adb5bd"),
    ], [b(None), b("rock", "pulse", "不平顺的触感")]),
    P(),
    F("fam", "w|rough|粗糙的；粗略的; ly|roughly|大约; ness|roughness|粗糙", "w>ly|+ly 大约; w>ness|+ness"),
], [(0, "touch", 0), (1, "senses", 2), (2, "fam", 2), (3, "senses", 1), (4, "touch", 1)], emblem="sandpile",
    d=[("roughly", "大约"), ("roughness", "粗糙")])

W("v000271", [
    P(),
    A("time", "turn", title="rough time 艰难时期", start="生活", end="不顺"),
], [(0, "senses", 0), (1, "time", 0)], emblem="sandpile", intro=("time", 0))

W("v000272", [
    P(),
    A("est", "estimate", title="rough estimate 粗略估算", exact="精确值", guess="≈ 大约"),
], [(0, "senses", 0), (1, "est", 0)], emblem="chart", intro=("est", 0))

W("v000273", [
    F("n", "s|singular|单数; p|plural|复数; iz|pluralize|使变复数; ity|plurality|多样性；相对多数", "s>p|相对; p>iz|+ize; p>ity|+ity"),
    M("ir", "child", [], [("child", "单数 singular"), ("children", "an irregular plural 不规则复数", "ren")]),
], [(0, "n", 1), (1, "n", 1), (2, "n", 2), (3, "n", 3), (4, "ir", 1)], emblem="chart",
    d=[("pluralize", "使变复数"), ("plurality", "多样性；相对多数")])

W("v000274", [
    P(),
    M("ir", "book", [], [("book", "单数名词"), ("books", "plural noun 复数名词", "s")]),
], [(0, "senses", 0), (1, "ir", 1)], emblem="book", intro=("ir", 0))

W("v000275", [
    P(),
    F("fam", "w|reckon|认为；估计; ing|reckoning|计算；清算; est|estimate|估计", "w>ing|+ing; w>est|近义"),
    F("cue", "w|reckon; that|reckon that|认为; cost|reckon the cost|估算", "w>that|看到 that; w>cost|看到 cost"),
], [(0, "senses", 0), (1, "senses", 1), (2, "fam", 2), (3, "cue", 2), (4, "cue", 1)], emblem="chart",
    d=[("reckoning", "计算；清算")])

W("v000276", [
    P(),
    A("est", "estimate", title="reckon the cost 估算成本", exact="实际成本", guess="估算"),
], [(0, "senses", 0), (1, "est", 0)], emblem="chart", intro=("est", 0))

W("v000277", [
    O("raid", [
        m("b", "building", (0, 0, -1), "目标建筑", "对方没有防备。"),
        m("p1", "person", (-2.4, 0, 1.2), "police raid", "警方突击搜查。", color="#1d3557"),
        m("p2", "person", (-1.8, 0, 1.6), "", "警员。", color="#1d3557"),
    ], [b(None), b(None, "approach", "没有防备时突然行动")]),
    P(),
    F("ph", "w|raid|突袭；搜查; er|raider|袭击者; air|air raid|空袭", "w>er|+er 人; w>air|搭配"),
], [(0, "raid", 0), (1, "raid", 1), (2, "senses", 1), (3, "ph", 2), (4, "raid", 1)], emblem="building",
    d=[("raider", "袭击者")])

W("v000278", [
    P(),
    O("raid", [
        m("b", "building", (0.6, 0, -0.6), "raid a building", "突袭建筑。"),
        m("p1", "person", (-2.2, 0, 1), "", "突袭者。", color="#212529"),
        m("p2", "person", (-1.6, 0, 1.5), "", "突袭者。", color="#212529"),
    ], [b(None), b(None, "approach", "raid a building 突袭建筑")]),
], [(0, "senses", 0), (1, "raid", 1)], emblem="building", intro=("raid", 0))

W("v000279", [
    O("garden", [
        m("hedge", "hedge", (0, 0, -0.4), "hedge 树篱", "挡在边界上的树篱。"),
        m("p", "person", (-1.8, 0, 0.8), "trim a hedge", "修剪树篱。", s=0.8),
    ], [b(None), b("hedge", "pulse", "挡在边界上")], ground="#8fb36b"),
    A("risk", "offset", title="hedging 对冲：降低风险", a="风险", b="对冲"),
    F("fam", "w|hedge|树篱；对冲; ing|hedging|对冲; row|hedgerow|一排树篱", "w>ing|+ing; w>row|合成"),
], [(0, "garden", 0), (1, "risk", 0), (2, "fam", 2), (3, "risk", 1), (4, "garden", 1)], emblem="hedge",
    d=[("hedging", "对冲"), ("hedgerow", "一排树篱")])

W("v000280", [
    P(),
    A("risk", "offset", title="hedge against 对冲……风险", a="价格风险", b="对冲"),
], [(0, "senses", 0), (1, "risk", 1)], emblem="hedge", intro=("risk", 0))

W("v000281", [
    F("forms", "w|swell|膨胀；肿大; pp|swollen|过去分词 / 形容词; ing|swelling|肿胀; up|swell up|肿起来", "w>pp|过去分词; w>ing|名词; w>up|短语"),
    O("ankle", [
        m("foot", "feet", (0, 0, 0), "swollen ankle 肿胀的脚踝", "脚踝肿起来。", s=1.2, swollen=True),
    ], [b(None), b("foot", "pulse", "swell up 肿起来")]),
], [(0, "ankle", 0), (1, "forms", 1), (2, "forms", 3)], emblem="feet",
    d=[("swelling", "肿胀")])

W("v000282", [
    O("pop", [
        m("balloon", "balloon", (0, 0, 0), "pop 砰", "突然响动：借声音联想。"),
    ], [b(None), b("balloon", "burst", "砰地一声")]),
    F("clip", "pp|popular|流行的; p|pop|pop music 流行音乐", "pp>p|简称"),
    F("ph", "w|pop|突然出现；砰; up|pop up|突然出现; ing|popping|爆裂声；跳动", "w>up|短语; w>ing|+ping"),
], [(0, "pop", 0), (1, "pop", 1), (2, "clip", 1), (3, "ph", 2), (4, "ph", 1)], emblem="balloon",
    d=[("popping", "爆裂声；跳动")])

W("v000283", [
    P(),
    O("stage", [
        m("stage", "stage", (0, 0, -0.6), "pop music", "流行音乐。"),
        m("singer", "person", (0, 0, -0.4), "歌手", "流行歌手。", color="#ff006e", hair="#ffd166"),
    ], [b(None), b("singer", "sing", "pop music 流行音乐")]),
], [(0, "senses", 0), (1, "stage", 1)], emblem="stage", intro=("stage", 0))

W("v000284", [
    P(),
    O("pop", [
        m("balloon", "balloon", (0, 0, 0), "with a pop", "砰的一声。", s=1.2),
    ], [b(None), b("balloon", "burst", "with a pop 砰的一声")]),
], [(0, "senses", 0), (1, "pop", 1)], emblem="balloon", intro=("pop", 0))

W("v000285", [
    O("fall", [
        m("puddle", "puddle", (0, 0, 0), "光滑表面", "slippery 滑的。"),
        m("p", "person", (0, 0, 0), "slip on 滑倒", "在光滑表面上滑倒。"),
    ], [b(None), b("p", "fall", "光滑表面带来的滑动")]),
    P(),
    F("fam", "w|slip|滑倒；疏忽；单据; ery|slippery|滑的; up|slip-up|小疏漏; pay|pay slip|工资单", "w>ery|+pery; w>up|名词; w>pay|单据"),
], [(0, "fall", 1), (1, "fall", 1), (2, "senses", 2), (3, "fam", 2), (4, "fam", 3), (5, "fall", 1)], emblem="puddle",
    d=[("slippery", "滑的"), ("slip-up", "小疏漏")])

W("v000286", [
    P(),
    O("tongue", [
        m("face", "face", (0, 0, 0), "a slip of the tongue", "话没控制住：口误。", mood="yell"),
    ], [b(None), b("face", "shake", "a slip of the tongue 口误")]),
], [(0, "senses", 0), (1, "tongue", 1)], emblem="face", intro=("tongue", 0))

W("v000287", [
    P(),
    O("pay", [
        m("doc", "document", (0, 0, 0), "pay slip 工资单", "一张小单据。", s=1.2),
    ], [b(None), b("doc", "pop", "pay slip 工资单")]),
], [(0, "senses", 0), (1, "pay", 1)], emblem="document", intro=("pay", 0))

W("v000288", [
    M("parts", "disintegrate", [("dis-", "prefix", "分离"), ("integrate", "root", "使成整体")],
      [("integrate", "integrate 使成整体"), ("disintegrate", "dis + integrate：完整的东西裂开", "dis")]),
    T("fam", "integr-", "完整", [("integration", "整合"), ("integrity", "完整；正直"), ("disintegrate", "解体")]),
    A("crumble", "crumble", title="disintegrate into 分解成……", whole="老纸", bits="细屑"),
], [(0, "crumble", 0), (1, "parts", 1), (2, "crumble", 1), (3, "fam", 3), (4, "crumble", 1), (5, "crumble", 1)], emblem="document",
    d=[("integration", "整合"), ("integrity", "完整；正直")])

W("v000289", [
    O("storm", [
        m("cloud", "cloud", (0, 2.6, 0), "a sense of doom", "像被宣判了不好的结局。", storm=True),
        m("p", "person", (0, 0, 0.6), "", "厄运将临。", s=0.8, color="#495057"),
    ], [b(None), b("cloud", "pulse", "厄运将临")], sky="#495057", ground="#6c757d"),
    P(),
    F("fam", "w|doom|厄运; ed|doomed|注定失败的; day|doomsday|末日", "w>ed|be doomed to; w>day|合成"),
], [(0, "storm", 0), (1, "storm", 1), (2, "senses", 1), (3, "fam", 2), (4, "storm", 1), (5, "storm", 1)], emblem="cloud",
    d=[("doomed", "注定失败的"), ("doomsday", "末日")])

W("v000290", [
    P(),
    A("down", "curb", title="be doomed to fail 注定失败", line="计划", flat="注定失败"),
], [(0, "senses", 0), (1, "down", 0)], emblem="cloud", intro=("down", 0))

W("v000291", [
    T("fam", "presume", "推测", [("presumption", "推定"), ("presumable", "可推测的"), ("presumably", "大概；想必", "-ly 副词")]),
    A("guess", "infer", title="presumably 大概（未完全证实）", clues="现有信息", guess="合理判断 ≈ 80%", sure="≠ certainly"),
], [(0, "guess", 0), (1, "fam", 3), (2, "guess", 1), (3, "guess", 1)], emblem="bulb",
    d=[("presumption", "推定")])

W("v000292", [
    T("fam", "cosmos", "宇宙", [("cosmic", "宇宙的"), ("cosmology", "宇宙学")]),
    O("space", [
        m("solar", "solar", (0, 0, 0), "the vast cosmos", "浩瀚有序的宇宙。"),
    ], [b(None), b("solar", "spin", "整体起源和演化")], sky="#0b132b", ground="#1c2541"),
    R("rel", "cosmology", "宇宙学", contrast=[("astronomy", "天文学")]),
], [(0, "fam", 2), (1, "space", 1), (2, "rel", 0), (3, "space", 0)], emblem="solar",
    d=[("cosmic", "宇宙的"), ("cosmology", "宇宙学")])

W("v000293", [
    F("fam", "ex|exterior|外部; ext|external|外部的; in|interior|内部", "ex>ext|相关; ex>in|相对"),
    O("house", [
        m("house", "house", (0, 0, 0), "building exterior 建筑外部", "走出屋门回头看外墙。", s=1.3),
        m("p", "person", (0, 0, 2.2), "", "从外面看。", s=0.8, r=3.14),
    ], [b(None), b("house", "spin", "外墙 exterior · 客厅 interior")]),
], [(0, "house", 0), (1, "fam", 2), (2, "house", 1), (3, "house", 1), (4, "house", 1)], emblem="house")

W("v000294", [
    P(),
    O("wall", [
        m("house", "house", (0, 0, 0), "exterior wall 外墙", "房子外面的墙。", s=1.3),
    ], [b(None), b("house", "pulse", "exterior wall 外墙")]),
], [(0, "senses", 0), (1, "wall", 1)], emblem="house", intro=("wall", 0))

W("v000295", [
    O("ball", [
        m("ball", "ball", (0, 0.8, 0), "perfect sphere 球体", "完美的球体。", s=4, color="#4ea8de"),
    ], [b(None), b("ball", "spin", "perfect sphere 完美球体")]),
    A("zone", "zone", title="sphere of influence 影响范围", centre="中心", ring="影响范围"),
    F("fam", "w|sphere|球体；领域; cal|spherical|球形的; hemi|hemisphere|半球", "w>cal|+ical; w>hemi|hemi- 半"),
], [(0, "ball", 0), (1, "zone", 0), (2, "fam", 2), (3, "zone", 1), (4, "zone", 1), (5, "ball", 1)], emblem="ball",
    d=[("spherical", "球形的"), ("hemisphere", "半球")])

W("v000296", [
    P(),
    A("zone", "zone", title="sphere of influence 势力范围", centre="中心", ring="势力范围"),
], [(0, "senses", 0), (1, "zone", 1)], emblem="ball", intro=("zone", 0))

W("v000297", [
    T("fam", "ridicule", "嘲笑", [("ridiculous", "荒唐可笑的")]),
    O("mock", [
        m("a", "face", (-1.4, 0, -0.4), "嘲笑的人", "把人当笑柄。", s=0.7, mood="grin"),
        m("b", "face", (1.4, 0, -0.4), "", "一起嘲弄。", s=0.7, mood="grin"),
        m("v", "face", (0, 0, 0.8), "被嘲笑的人", "subject to ridicule 受到嘲笑。", s=0.8, mood="cry"),
    ], [b(None), b("a", "bounce", "当众嘲弄")]),
    R("rel", "ridicule", "嘲笑", related=[("laugh", "普通的笑"), ("mock", "嘲弄")]),
], [(0, "mock", 0), (1, "fam", 1), (2, "mock", 1), (3, "rel", 0), (4, "mock", 1)], emblem="face",
    d=[("ridiculous", "荒唐可笑的")])

W("v000298", [
    P(),
    O("mock", [
        m("a", "face", (-1, 0, 0), "ridicule someone for", "因……嘲笑某人。", s=0.8, mood="grin"),
        m("v", "face", (1, 0, 0), "被嘲笑", "被当成笑柄。", s=0.8, mood="cry"),
    ], [b(None), b("a", "bounce", "ridicule someone for 因……嘲笑某人")]),
], [(0, "senses", 0), (1, "mock", 1)], emblem="face", intro=("mock", 0))

W("v000299", [
    A("no", "veto", title="exercise a veto 行使否决权", plan="提案", stamp="VETO 否决"),
    F("rel", "w|veto|否决（拉丁：我禁止）; ed|vetoed|已经被否决的; rej|reject|更宽泛的拒绝", "w>ed|+ed; w>rej|对比"),
], [(0, "no", 0), (1, "no", 0), (2, "rel", 2), (3, "no", 1), (4, "no", 1)], emblem="document",
    d=[("vetoed", "已经被否决的")])

W("v000300", [
    P(),
    A("no", "veto", title="veto a proposal 否决提案", plan="proposal", stamp="VETO"),
], [(0, "senses", 0), (1, "no", 1)], emblem="document", intro=("no", 0))
