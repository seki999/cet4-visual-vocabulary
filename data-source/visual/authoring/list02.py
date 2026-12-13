from visual_dsl import *  # noqa: F401,F403

W("v000051", [
    A("worth", "balance", title="worthwhile 值得花时间", left="付出：一个周末", right="收获：很大", verdict="worth it ✓"),
    M("parts", "worthwhile", [("worth", "root", "值得"), ("while", "root", "一段时间")],
      [("worth", "worth 值得"), ("worthwhile", "worth + while：值得花时间或精力", "while")]),
    F("forms", "w|worth|值得; y|worthy|值得的; less|worthless|毫无价值的", "w>y|+y; w>less|+less 无"),
], [(0, "worth", 0), (1, "parts", 1), (2, "forms", 2), (3, "worth", 1), (4, "worth", 1)], emblem="chart")

W("v000052", [
    O("mills", [
        m("wind", "windmill", (-1.6, 0, 0), "mill 磨坊", "研磨谷物的设备和场所。"),
        m("steel", "factory", (1.7, 0, -0.4), "steel mill 钢铁厂", "强调加工设施的 mill。"),
    ], [b(None), b("wind", "spin", "研磨设备或场所"), b("steel", "pulse", "steel mill 钢铁厂")], ground="#9cbf6b"),
    P(),
    T("fam", "mill", "磨坊；碾磨", [("milling", "碾磨；加工", "+ing"), ("millstone", "磨盘", "mill + stone")]),
], [(0, "mills", 1), (1, "mills", 1), (2, "mills", 2), (3, "senses", 1), (4, "fam", 2), (5, "senses", 1), (6, "mills", 2)], emblem="windmill",
    d=[("milling", "碾磨；加工"), ("millstone", "磨盘")])

W("v000053", [
    P(),
    O("grind", [
        m("stone", "millstone", (0, 0, 0), "mill grain 磨谷物", "磨盘转动，把谷物碾碎。"),
        m("wheat", "wheat", (1.8, 0, -0.4), "谷物", "待磨的谷物。", s=0.7),
    ], [b(None), b("stone", "grind", "mill grain 磨谷物")]),
], [(0, "senses", 0), (1, "grind", 1)], emblem="millstone", intro=("grind", 0))

W("v000054", [
    O("stop", [
        m("road", "road", (0, 0, 0), "", "车道。"),
        m("car", "car", (-2.4, 0, 0.2), "apply the brakes 踩刹车", "刹车让车停下。", s=1.2),
        m("sign", "signboard", (2.4, 0, -1.2), "STOP", "前方停车。", text="STOP"),
    ], [b(None), b("car", "brake", "brake 让车停下")]),
    P(),
    F("fam", "w|brake|刹车; ing|braking|制动; ped|brake pedal|刹车踏板", "w>ing|+ing; w>ped|合成"),
    H("sound", [("brake", "/breɪk/", "刹车：让车停下"), ("break", "/breɪk/", "打破；弄坏")], True, "brake 与 break 同音，拼写不同。"),
], [(0, "stop", 0), (1, "senses", 1), (2, "fam", 2), (3, "sound", 0), (4, "stop", 1)], emblem="car")

W("v000055", [
    P(),
    O("stop", [
        m("road", "road", (0, 0, 0), "", "车道。"),
        m("car", "car", (-2.4, 0, 0.2), "brake sharply 急刹车", "猛地刹车，车迅速停住。", s=1.2),
    ], [b(None), b("car", "brake", "brake sharply 急刹车")]),
], [(0, "senses", 0), (1, "stop", 1)], emblem="car", intro=("stop", 0))

W("v000056", [
    O("ship", [
        m("ship", "ship", (0, 0, 0), "upper deck 上层甲板", "船上开阔的平台。", s=1.3),
        m("sea", "sea", (0, 0, 0), "", "海面。"),
    ], [b(None), b("ship", "sail", "船上的甲板")], sky="#9fd3f2"),
    P(),
    O("party", [
        m("stage", "stage", (0, 0, -0.6), "庆典场地", "deck out：把场地装饰起来。"),
        m("flags", "bunting", (0, 2.2, 0), "彩旗", "给场地挂上装饰。"),
    ], [b(None), b("flags", "pop", "deck out 装饰；打扮")]),
    F("fam", "w|deck|甲板; ing|decking|铺板; sun|sun deck|日光甲板", "w>ing|+ing; w>sun|合成"),
], [(0, "ship", 0), (1, "senses", 2), (2, "fam", 2), (3, "party", 1), (4, "ship", 1)], emblem="ship")

W("v000057", [
    P(),
    O("party", [
        m("stage", "stage", (0, 0, -0.6), "庆典场地", "deck out：装饰场地或打扮人。"),
        m("flags", "bunting", (0, 2.2, 0), "deck out 装饰", "挂满彩旗。"),
        m("p", "person", (1.8, 0, 0.8), "打扮好的人", "deck oneself out：打扮自己。", color="#b5179e"),
    ], [b(None), b("flags", "pop", "deck out 装饰；打扮")]),
], [(0, "senses", 0), (1, "party", 1)], emblem="bunting", intro=("party", 0))

W("v000058", [
    O("hatch", [
        m("door", "hatchdoor", (0, 0, 0), "hatch 舱口", "船上或飞机上的小门。"),
    ], [b(None), b("door", "open", "open the hatch 打开舱口")]),
    P(),
    T("fam", "hatch", "孵化", [("hatchling", "刚孵出的幼体", "+ling"), ("hatchery", "孵化场", "+ery 场所")]),
    O("nest", [
        m("nest", "nest", (0, 0, 0), "孵出来", "把计划像小鸟一样“孵出来”。"),
        m("idea", "bulb", (1.4, 0, 0), "计划", "策划好的计划。", s=0.6),
    ], [b(None), b("nest", "hatch", "计划像小鸟一样孵出来")]),
], [(0, "hatch", 1), (1, "senses", 2), (2, "fam", 2), (3, "nest", 1), (4, "hatch", 1)], emblem="hatchdoor",
    d=[("hatchling", "刚孵出的幼体"), ("hatchery", "孵化场")])

W("v000059", [
    P(),
    O("nest", [
        m("nest", "nest", (0, 0, 0), "eggs hatch 蛋孵化", "蛋壳裂开，小鸟钻出来。", s=1.3),
    ], [b(None), b("nest", "hatch", "eggs hatch 蛋孵化")]),
], [(0, "senses", 0), (1, "nest", 1)], emblem="nest", intro=("nest", 0))

W("v000060", [
    P(),
    O("plot", [
        m("a", "person", (-0.7, 0, 0), "策划的人", "两人凑在一起密谋。", color="#3a3a3a"),
        m("b", "person", (0.7, 0, 0), "", "另一个策划者。", color="#5a3d6e"),
        m("plan", "bulb", (0, 2.2, 0), "hatch a plan", "慢慢“孵”出一个计划。", s=0.7),
    ], [b(None), b("plan", "pop", "hatch a plan 策划计划")]),
], [(0, "senses", 0), (1, "plot", 1)], emblem="bulb", intro=("plot", 0))

W("v000061", [
    O("ride", [
        m("horse", "horse", (-1.4, 0, 0), "马鞍 saddle", "压在马背上的马鞍。"),
        m("bike", "bicycle", (1.6, 0, 0.4), "bicycle saddle 车座", "自行车的车座也叫 saddle。"),
    ], [b(None), b("horse", "pulse", "马背上的马鞍"), b("bike", "pulse", "bicycle saddle 自行车座")], ground="#a7c47a"),
    A("load", "burden", title="saddle someone with 把责任压到某人身上", load="责任 / 债务", who="某人"),
    P(),
], [(0, "ride", 1), (1, "ride", 2), (2, "load", 0), (3, "senses", 0), (4, "ride", 2)], emblem="horse")

W("v000062", [
    P(),
    A("load", "burden", title="saddle someone with 使背负……", load="debt 债务", who="背负的人"),
], [(0, "senses", 0), (1, "load", 1)], emblem="horse", intro=("load", 0))

W("v000063", [
    O("three", [
        m("tree", "tree", (-2, 0, -0.4), "tree trunk 树干", "树的主干。"),
        m("car", "car", (0.2, 0, 0.6), "car trunk 后备箱", "车后放行李的空间。", s=1.1, trunk=True),
        m("ele", "elephant", (2.2, 0, -0.6), "elephant's trunk 象鼻", "象脸前的长鼻。", s=0.8),
    ], [b(None), b("tree", "pulse", "树干"), b("car", None, "后备箱"), b("ele", "swing", "象鼻")], ground="#a7c47a"),
    R("rel", "trunk", "树干；后备箱；象鼻", related=[("boot", "后备箱（英）"), ("bark", "树皮")]),
    P(),
], [(0, "three", 1), (1, "three", 0), (2, "rel", 0), (3, "senses", 2), (4, "three", 1)], emblem="tree")

W("v000064", [
    P(),
    O("car", [
        m("car", "car", (0, 0, 0), "car trunk 后备箱", "美式英语：汽车后备箱。", s=1.5, trunk=True),
        m("bags", "crates", (-2, 0, 0), "行李", "放进后备箱的行李。", s=0.5),
    ], [b(None), b("car", "open", "car trunk 汽车后备箱")]),
], [(0, "senses", 0), (1, "car", 1)], emblem="car", intro=("car", 0))

W("v000065", [
    P(),
    O("ele", [
        m("ele", "elephant", (0, 0, 0), "elephant's trunk 象鼻", "大象长长的鼻子。", s=1.2),
    ], [b(None), b("ele", "swing", "elephant's trunk 象鼻")], ground="#c9b27a"),
], [(0, "senses", 0), (1, "ele", 1)], emblem="elephant", intro=("ele", 0))

W("v000066", [
    O("tyre", [
        m("tyre", "tyre", (0, 0, 0), "tyre 轮胎", "车轮外面的橡胶胎。"),
        m("gauge", "weighscale", (1.8, 0, 0.4), "tyre pressure 胎压", "仪表显示气压偏低。", s=0.5, reading="LOW"),
    ], [b(None), b("tyre", "spin", "tyre 轮胎"), b("tyre", "squash", "flat tyre 爆胎；瘪胎")]),
    H("sound", [("tyre", "/ˈtaɪər/", "轮胎（英式）"), ("tire", "/ˈtaɪər/", "轮胎（美式）；疲劳")], True, "tyre 是英式拼写，美式常写 tire。"),
    F("fam", "w|tyre|轮胎; p|tyre pressure|胎压; sp|spare tyre|备用轮胎", "w>p|气压; w>sp|备用"),
], [(0, "tyre", 1), (1, "sound", 0), (2, "fam", 2), (3, "tyre", 0), (4, "tyre", 2)], emblem="tyre")

W("v000067", [
    A("cope", "juggle", title="cope with 应付……", tasks="任务突然加倍", plan="重新排序撑过去"),
    R("rel", "cope", "应付", related=[("coping strategy", "应对策略"), ("manage", "设法处理")]),
], [(0, "cope", 0), (1, "cope", 1), (2, "rel", 0), (3, "cope", 1), (4, "cope", 1)], emblem="person")

W("v000068", [
    O("beams", [
        m("girder", "girder", (-1.4, 0, 0), "steel beam 钢梁", "长条形的横梁。"),
        m("torch", "torch", (1.4, 0, 0.4), "beam of light 光束", "长条形的光束。"),
    ], [b(None), b("girder", "pulse", "长条形：横梁"), b("torch", "pulse", "长条形：光束")]),
    O("smile", [
        m("face", "face", (0, 0, 0), "beam 笑容满面", "脸像亮了起来。", mood="beam"),
    ], [b(None), b("face", "pulse", "笑容满面")]),
    P(),
    F("use", "w|beam|梁；光束; hi|high beam|远光灯; sup|support beam|承重梁", "w>hi|光束; w>sup|横梁"),
], [(0, "beams", 1), (1, "beams", 2), (2, "smile", 1), (3, "use", 2), (4, "senses", 1), (5, "beams", 1)], emblem="girder")

W("v000069", [
    P(),
    O("light", [
        m("torch", "torch", (0, 0, 0), "beam of light 一束光", "手电筒射出的一束光。", s=1.3),
    ], [b(None), b("torch", "pulse", "beam of light 一束光")], sky="#1d2b3a", ground="#2b3a4a"),
], [(0, "senses", 0), (1, "light", 1)], emblem="torch", intro=("light", 0))

W("v000070", [
    P(),
    O("smile", [
        m("face", "face", (0, 0, 0), "beam with pride", "自豪得笑容满面。", mood="beam"),
        m("cup", "cup", (1.6, 0, 0.3), "奖杯", "得奖后满脸自豪。", s=0.8),
    ], [b(None), b("face", "bounce", "beam with pride 自豪地笑容满面")]),
], [(0, "senses", 0), (1, "smile", 1)], emblem="face", intro=("smile", 0))

W("v000071", [
    O("faces", [
        m("grin", "face", (-1, 0, 0), "grin 咧嘴笑", "露齿咧嘴笑。", mood="grin"),
        m("smile", "face", (1.2, 0, 0), "smile 微笑", "一般的微笑，不露齿。", s=0.8, mood="smile"),
    ], [b(None), b("grin", "pulse", "露齿咧嘴笑"), b("grin", "bounce", "笑得更开")]),
    P(),
], [(0, "faces", 1), (1, "faces", 1), (2, "senses", 1), (3, "faces", 0), (4, "faces", 2), (5, "faces", 2)], emblem="face",
    d=[("grinning", "笑着的")])

W("v000072", [
    P(),
    O("face", [
        m("face", "face", (0, 0, 0), "with a grin 咧嘴笑着", "脸上带着露齿的笑。", s=1.2, mood="grin"),
    ], [b(None), b("face", "bounce", "with a grin 咧嘴笑着")]),
], [(0, "senses", 0), (1, "face", 1)], emblem="face", intro=("face", 0))

W("v000073", [
    O("angry", [
        m("face", "face", (0, 0, 0), "madden 使发狂", "越来越生气。", mood="angry"),
    ], [b(None), b("face", "shake", "使非常生气")]),
    M("parts", "madden", [("mad", "root", "愤怒；发狂"), ("-en", "suffix", "使变得")],
      [("mad", "mad 愤怒"), ("madden", "mad + d + en：使变得愤怒", "den"), ("maddening", "令人恼火的", "ing")]),
    F("like", "en|-en 使变得; sad|sadden|使伤心; hard|harden|使变硬; mad|madden|使生气", "en>sad|sad + en; en>hard|hard + en; en>mad|mad + en"),
], [(0, "angry", 1), (1, "parts", 1), (2, "like", 3), (3, "parts", 2), (4, "angry", 1)], emblem="face",
    d=[("maddening", "令人恼火的")])

W("v000074", [
    O("cry", [
        m("face", "face", (0, 0, 0), "weep 哭泣", "眼泪不断掉下来。", mood="cry"),
    ], [b(None), b("face", "pulse", "不一定大声，但眼泪不停")]),
    F("forms", "w|weep|哭泣; past|wept|过去式/过去分词; ing|weeping|哭泣的; tear|tear|眼泪", "w>past|不规则; w>ing|+ing; w>tear|相关"),
], [(0, "cry", 0), (1, "forms", 1), (2, "forms", 3), (3, "cry", 1), (4, "cry", 1)], emblem="face",
    d=[("wept", "过去式和过去分词"), ("weeping", "哭泣的")])

W("v000075", [
    A("loud", "sound", title="yell 大喊", source="yell!", level="音量"),
    O("stands", [
        m("fan", "face", (0, 0, 0), "yell 大喊", "张大嘴大喊。", mood="yell"),
        m("crowd", "person", (-1.6, 0, -0.8), "嘈杂的看台", "人声鼎沸。", s=0.8),
        m("crowd2", "person", (1.6, 0, -0.8), "", "看台上的观众。", s=0.8, color="#e76f51"),
    ], [b(None), b("fan", "bounce", "正常音量压不过人声")]),
    R("rel", "yell", "大喊", synonym=[("shout", "喊叫")], antonym=[("whisper", "耳语")]),
    P(),
], [(0, "loud", 0), (1, "loud", 0), (2, "senses", 1), (3, "rel", 0), (4, "stands", 1), (5, "stands", 1)], emblem="face")

W("v000076", [
    P(),
    A("loud", "sound", title="give a yell 大喊一声", source="一声大喊", level="音量"),
], [(0, "senses", 0), (1, "loud", 0)], emblem="face", intro=("loud", 0))

W("v000077", [
    O("frown", [
        m("face", "face", (0, 0, 0), "frown 皱眉", "眉头收紧。", mood="frown"),
    ], [b(None), b("face", "shake", "眉头收紧：不赞成")]),
    P(),
    R("rel", "frown", "皱眉", related=[("scowl", "更凶的皱眉"), ("frown on / upon", "不赞成")]),
], [(0, "frown", 0), (1, "senses", 1), (2, "rel", 0), (3, "frown", 1), (4, "frown", 1)], emblem="face")

W("v000078", [
    P(),
    O("face", [
        m("face", "face", (0, 0, 0), "with a frown 皱着眉", "脸上是皱眉的表情。", s=1.2, mood="frown"),
    ], [b(None), b("face", "pulse", "with a frown 皱着眉")]),
], [(0, "senses", 0), (1, "face", 1)], emblem="face", intro=("face", 0))

W("v000079", [
    T("fam", "hate", "恨", [("hatred", "仇恨（情绪）", "+red 名词"), ("hateful", "可憎的", "+ful")]),
    O("face", [
        m("face", "face", (0, 0, 0), "hatred 憎恨", "强烈的憎恨情绪。", mood="angry"),
    ], [b(None), b("face", "pulse", "hatred of / for")]),
    R("rel", "hatred", "仇恨", related=[("dislike", "较温和的不喜欢")]),
], [(0, "face", 0), (1, "fam", 1), (2, "rel", 0), (3, "face", 1), (4, "face", 1)], emblem="face",
    d=[("hateful", "可憎的")])

W("v000080", [
    O("face", [
        m("face", "face", (0, 0, 0), "spite 恶意", "出于恶意故意刁难。", mood="angry"),
    ], [b(None), b("face", "pulse", "out of spite 出于恶意")]),
    F("ph", "w|spite|恶意; out|out of spite|出于恶意; in|in spite of|尽管（与恶意无关）; ful|spiteful|怀有恶意的",
      "w>out|恶意; w>in|让步结构; w>ful|+ful"),
    P(),
], [(0, "face", 0), (1, "face", 1), (2, "ph", 2), (3, "ph", 3), (4, "senses", 2), (5, "face", 1)], emblem="face",
    d=[("spiteful", "怀有恶意的")])

W("v000081", [
    P(),
    O("tease", [
        m("a", "person", (-1, 0, 0), "故意刁难", "spite someone：故意让人不痛快。", color="#3a3a3a"),
        m("face", "face", (1.2, 0, 0), "被刁难的人", "被惹恼了。", mood="angry"),
    ], [b(None), b("face", "shake", "spite someone 故意刁难某人")]),
], [(0, "senses", 0), (1, "tease", 1)], emblem="face", intro=("tease", 0))

W("v000082", [
    O("clap", [
        m("hands", "hands", (0, 0, 0), "clap 拍手", "两掌碰撞：动作和声音。"),
    ], [b(None), b("hands", "clap", "两掌碰撞")]),
    F("n", "w|clap|拍手; ing|clapping|拍手; ap|applause|掌声整体; one|a clap|一次拍手声", "w>ing|+ing; w>one|名词; one>ap|一连串"),
    P(),
], [(0, "clap", 1), (1, "clap", 1), (2, "n", 2), (3, "senses", 1), (4, "n", 3), (5, "clap", 1)], emblem="hands")

W("v000083", [
    P(),
    O("audience", [
        m("hands", "hands", (0, 0, 0), "a round of applause", "一阵掌声。"),
        m("a", "person", (-1.6, 0, -0.6), "观众", "一起鼓掌。", s=0.8),
        m("b", "person", (1.6, 0, -0.6), "", "观众。", s=0.8, color="#2a9d8f"),
    ], [b(None), b("hands", "clap", "a round of applause 一阵掌声")]),
], [(0, "senses", 0), (1, "audience", 1)], emblem="hands", intro=("audience", 0))

W("v000084", [
    O("circus", [
        m("clown", "clown", (0, 0, 0), "circus clown 马戏团小丑", "表演小丑。"),
        m("stage", "stage", (0, 0, -1.2), "舞台", "马戏团舞台。", s=0.9),
    ], [b(None), b("clown", "bounce", "clown around 胡闹")]),
    F("use", "w|clown|小丑; ar|clown around|胡闹; ish|clownish|滑稽夸张的", "w>ar|动词短语; w>ish|+ish"),
    P(senses=[("circus clown", "表演小丑", "舞台角色"), ("a class clown", "举止滑稽的人", "日常评价")], active=0),
], [(0, "circus", 0), (1, "senses", 1), (2, "use", 2), (3, "senses", 1), (4, "circus", 1)], emblem="clown")

W("v000085", [
    O("school", [
        m("school", "building", (0, 0, -1), "学校", "school principal：学校的主要负责人。"),
        m("head", "person", (0, 0, 1), "principal 校长", "居主要地位的人。", s=1.2, color="#1d3557"),
    ], [b(None), b("head", "pulse", "居主要地位")]),
    H("sound", [("principal", "/ˈprɪnsəpəl/", "校长；主要的；本金"), ("principle", "/ˈprɪnsəpəl/", "原则")], True, "principal 和 principle 同音。"),
    P(),
], [(0, "school", 0), (1, "school", 1), (2, "sound", 0), (3, "senses", 1), (4, "school", 1)], emblem="building")

W("v000086", [
    P(),
    A("rank", "ladder", title="principal reason 主要原因", top="主要原因", items="次要原因;其他因素"),
], [(0, "senses", 0), (1, "rank", 0)], emblem="building", intro=("rank", 0))

W("v000087", [
    O("walk", [
        m("p", "person", (0, 0, 0), "pace 步速", "移动或进展的速度。"),
        m("path", "path", (0, 0, 0), "", "脚下的路。", r=1.57),
    ], [b(None), b("p", "walk", "脚步先快后慢")], act=True),
    P(),
    F("fam", "w|pace|速度；节奏; mk|pacemaker|起搏器；领跑者; ed|paced|按一定节奏进行", "w>mk|+maker; w>ed|+d"),
], [(0, "walk", 1), (1, "senses", 1), (2, "fam", 2), (3, "walk", 1), (4, "walk", 1)], emblem="person",
    d=[("pacemaker", "起搏器；领跑者"), ("paced", "按一定节奏进行的")])

W("v000088", [
    P(),
    O("room", [
        m("p", "person", (0, 0, 0), "pace back and forth", "来回踱步。"),
    ], [b(None), b("p", "pace", "pace back and forth 来回踱步")], act=True),
], [(0, "senses", 0), (1, "room", 1)], emblem="person", intro=("room", 0))

W("v000089", [
    O("hall", [
        m("table", "table", (0, 0, 0), "school canteen 学校食堂", "学校或单位的食堂。"),
        m("tray", "tray", (0, 0.85, 0), "餐盘", "午餐排队打饭。", s=0.6),
        m("a", "person", (-2, 0, 0.8), "排队", "午餐排队。", s=0.8),
        m("flask", "bottle", (2, 0, 0.6), "随身水壶", "canteen 也可指户外用的随身水壶。", color="#6b8f4e"),
    ], [b(None), b("a", "walk", "先想午餐排队"), b("flask", "pulse", "户外：随身水壶")]),
    R("rel", "canteen", "食堂", related=[("cafeteria", "自助式餐厅"), ("dining hall", "公共餐厅")]),
], [(0, "hall", 0), (1, "hall", 2), (2, "rel", 0), (3, "hall", 1), (4, "hall", 0)], emblem="table")

W("v000090", [
    O("grad", [
        m("scroll", "scroll", (0, 0, 0.4), "diploma 文凭", "毕业典礼递来的纸质文件。"),
        m("cap", "gradcap", (0, 0, -0.8), "毕业典礼", "毕业时获得 diploma。"),
        m("p", "person", (-1.8, 0, 0), "毕业生", "receive a diploma 获得文凭。"),
    ], [b(None), b("scroll", "pop", "纸质证书 diploma")]),
    R("rel", "diploma", "文凭", contrast=[("degree", "学位"), ("certificate", "证明文件")]),
], [(0, "grad", 0), (1, "rel", 0), (2, "grad", 1), (3, "grad", 1)], emblem="scroll")

W("v000091", [
    M("clip", "dormitory", [("dorm", "root", "dormitory 的缩略")], [("dormitory", "完整形式"), ("dorm", "口语缩略：dorm", "dorm")]),
    O("room", [
        m("bed", "bunkbed", (-1, 0, 0), "dorm room 宿舍", "学生共同居住的房间。"),
        m("b", "building", (1.8, 0, -1), "college dorm", "大学宿舍楼。", s=0.8),
        m("mate", "person", (0.6, 0, 1), "roommate 室友", "同住一个房间的人。", s=0.8),
    ], [b(None), b("mate", "bounce", "dorm room · roommate")]),
], [(0, "room", 0), (1, "clip", 1), (2, "room", 1), (3, "room", 0)], emblem="bunkbed")

W("v000092", [
    F("from", "ph|drop out|退出（短语）; n|dropout|退出者；辍学者; sch|drop out of school|辍学; rate|dropout rate|辍学率",
      "ph>n|合写成名词; ph>sch|动作; n>rate|比例"),
    A("leave", "leave", title="dropout 辍学者", rate="dropout rate 辍学率"),
], [(0, "leave", 0), (1, "from", 1), (2, "from", 3), (3, "leave", 1), (4, "leave", 1)], emblem="building")

W("v000093", [
    M("clip", "gymnasium", [("gym", "root", "gymnasium 的缩略")], [("gymnasium", "体育馆；室内运动场"), ("gym", "缩略：gym", "gym")]),
    T("fam", "gym-", "体育；体操", [("gymnastics", "体操"), ("gymnast", "体操运动员")]),
    O("hall", [
        m("hoop", "hoop", (0, 0, -1.2), "school gymnasium", "木地板体育馆。"),
        m("ball", "ball", (0.4, 0, 0.6), "篮球", "体育馆里的球。", color="#e76f51"),
        m("g", "person", (-1.4, 0, 0.4), "gymnast", "体操运动员。"),
    ], [b(None), b("ball", "bounce", "school gymnasium 学校体育馆")], ground="#d8a86a"),
], [(0, "hall", 0), (1, "clip", 1), (2, "fam", 2), (3, "hall", 1), (4, "hall", 1)], emblem="hoop",
    d=[("gymnastics", "体操"), ("gymnast", "体操运动员")])

W("v000094", [
    O("stage", [
        m("stage", "stage", (0, 0, -0.8), "公开朗诵", "在台上朗读诗文。"),
        m("p", "person", (0, 0, -0.6), "recite a poem", "凭记忆背出诗。"),
        m("poem", "scroll", (1.4, 0.6, 0.4), "诗", "要背诵的诗。", s=0.6),
    ], [b(None), b("p", "sing", "背诵；朗诵")]),
    F("fam", "w|recite|背诵；朗诵; tion|recitation|背诵；朗诵; al|recital|独奏会；逐项叙述", "w>tion|+ation; w>al|+al"),
], [(0, "stage", 0), (1, "stage", 1), (2, "fam", 1), (3, "fam", 2), (4, "stage", 1)], emblem="scroll",
    d=[("recitation", "背诵；朗诵"), ("recital", "独奏会；逐项叙述")])

W("v000095", [
    A("cal", "calendar", title="semester 学期", a="秋季学期 · 报到", b="春季学期 · 返校"),
    R("rel", "semester", "学期", contrast=[("term", "学期（更泛）"), ("trimester", "三学期制的学期")]),
], [(0, "cal", 0), (1, "cal", 0), (2, "rel", 0), (3, "cal", 1), (4, "cal", 1)], emblem="building")

W("v000096", [
    P(),
    F("ph", "w|bound|; to|bound to|一定会; place|Tokyo-bound|开往东京的; v|bound (v.)|跳跃; bind|bind → bound|bind 的过去式",
      "w>to|形容词; w>place|地点 + bound; w>v|动词; w>bind|过去式"),
], [(0, "senses", 0), (1, "ph", 1), (2, "ph", 2), (3, "ph", 3), (4, "ph", 4), (5, "senses", 1)], emblem="train")

W("v000097", [
    P(),
    O("train", [
        m("train", "train", (-1.5, 0, 0), "Tokyo-bound train", "开往东京的列车。"),
        m("sign", "signboard", (2.4, 0, -1), "TOKYO →", "目的地：东京。", text="TOKYO →"),
    ], [b(None), b("train", "slide", "Tokyo-bound train 开往东京的列车")]),
], [(0, "senses", 0), (1, "train", 1)], emblem="train", intro=("train", 0))

W("v000098", [
    P(),
    O("stairs", [
        m("stairs", "stairs", (0, 0, 0), "楼梯", "bound up the stairs。"),
        m("p", "person", (-1.6, 0, 0), "跳着上楼", "一步跨几级，快速往上跳。", s=0.8),
    ], [b(None), b("p", "jump", "bound up the stairs 跳着上楼")], act=True),
], [(0, "senses", 0), (1, "stairs", 1)], emblem="stairs", intro=("stairs", 0))

W("v000099", [
    O("carry", [
        m("p", "person", (-0.8, 0, 0), "接下任务", "郑重接下并着手处理的事。"),
        m("box", "crates", (0.9, 0, 0.2), "a project", "undertake a project 承担项目。", s=0.6),
    ], [b(None), b("p", "carry", "郑重接下并着手做")], act=True),
    M("parts", "undertake", [("under", "root", "under"), ("take", "root", "take")],
      [("undertake", "under + take：已形成固定词义"), ("undertaking", "任务；承诺", "ing"), ("undertaken", "过去分词", "en")]),
], [(0, "carry", 0), (1, "parts", 0), (2, "carry", 1), (3, "parts", 2), (4, "carry", 1)], emblem="crates",
    d=[("undertaking", "任务；承诺"), ("undertaken", "过去分词")])

W("v000100", [
    P(senses=[("a bachelor", "单身男子", "婚姻状态"), ("bachelor's degree", "学士学位", "学历")], active=0),
    O("grad", [
        m("cap", "gradcap", (0, 0, 0), "bachelor's degree", "学士学位：学历用语。"),
        m("scroll", "scroll", (1.4, 0, 0.4), "学位证书", "本科毕业获得学士学位。", s=0.8),
        m("p", "person", (-1.4, 0, 0), "undergraduate 本科生", "读学士学位的学生。"),
    ], [b(None), b("cap", "pop", "bachelor's degree 学士学位")]),
], [(0, "senses", 0), (1, "senses", 0), (2, "grad", 1), (3, "senses", 1), (4, "grad", 1)], emblem="gradcap")
