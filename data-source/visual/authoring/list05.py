from visual_dsl import *  # noqa: F401,F403

W("v000201", [
    O("build", [
        m("house", "building", (0.6, 0, -0.4), "建筑", "工程赖以成立的基础。"),
        m("stone", "stoneblock", (-0.9, 0, 0.6), "cornerstone 基石", "建筑角上的基石。", text="1925"),
    ], [b(None), b("stone", "pop", "corner + stone = 角上的基石"), b("house", "pulse", "引申：……的基础")]),
    M("parts", "cornerstone", [("corner", "root", "角落"), ("stone", "root", "石头")],
      [("corner", "corner 角落"), ("cornerstone", "corner + stone：建筑角上的基石", "stone")]),
    R("rel", "cornerstone", "基石", contrast=[("foundation", "基础"), ("milestone", "里程碑")]),
], [(0, "build", 0), (1, "parts", 1), (2, "build", 2), (3, "rel", 0), (4, "build", 2)], emblem="stoneblock")

W("v000202", [
    T("fam", "forest", "森林", [("forestry", "林业；森林管理", "+ry 活动"), ("forester", "林业工作者", "+er 人"), ("reforestation", "重新造林", "re- 再")]),
    O("woods", [
        m("p1", "pine", (-1.6, 0, -0.6), "森林", "森林本身是 forest。"),
        m("p2", "pine", (0, 0, -1.2), "", "成片的树木。"),
        m("sap", "pot", (1.4, 0, 0.8), "种植", "从种植开始。", s=0.6),
        m("forester", "person", (0.4, 0, 0.6), "forester 林业工作者", "种植、保护、利用的整套管理。", color="#386641"),
    ], [b(None), b("sap", "pop", "种植 → 保护 → 利用")], ground="#7ea35b"),
], [(0, "woods", 0), (1, "fam", 1), (2, "fam", 3), (3, "woods", 1), (4, "woods", 1)], emblem="pine",
    d=[("forester", "林业工作者"), ("reforestation", "重新造林")])

W("v000203", [
    O("field", [
        m("paddy", "paddy", (0, 0, 0), "paddy field 稻田", "水面反光和成排秧苗。"),
        m("farmer", "person", (1.8, 0, 1.2), "插秧", "稻作语境：水田。", s=0.8, color="#bc6c25"),
    ], [b(None), b("paddy", "pulse", "水面反光 · 成排秧苗")], sky="#bde0fe"),
    F("ph", "w|paddy|稻田；稻谷; f|paddy field|稻田; r|rice paddy|稻田", "w>f|搭配; w>r|搭配"),
], [(0, "field", 0), (1, "field", 1), (2, "ph", 2), (3, "field", 1), (4, "field", 1)], emblem="paddy")

W("v000204", [
    O("fruit", [
        m("fresh", "apple", (-1, 0, 0), "新鲜", "新鲜的水果。"),
        m("rotten", "apple", (1, 0, 0), "rotten fruit 腐烂水果", "变软发臭的水果。", rotten=True),
    ], [b(None), b("rotten", "squash", "rot → rotten 腐坏的状态")]),
    F("forms", "rot|rot|腐烂（名/动）; ten|rotten|腐烂的；糟糕的; ing|rotting|正在腐烂的", "rot>ten|+ten 状态; rot>ing|+t+ing"),
    P(),
], [(0, "fruit", 0), (1, "senses", 1), (2, "forms", 2), (3, "fruit", 1), (4, "fruit", 1)], emblem="apple",
    d=[("rot", "腐烂"), ("rotting", "正在腐烂的")])

W("v000205", [
    P(),
    A("luck", "luck", title="rotten luck 倒霉透顶", whole="运气糟糕透顶", part="倒霉 100%"),
], [(0, "senses", 0), (1, "luck", 0)], emblem="apple", intro=("luck", 0))

W("v000206", [
    O("sew", [
        m("needle", "needle", (0, 0, 0), "sew 缝", "用针线把两块布的一条边接起来。"),
    ], [b(None), b("needle", "sew", "sew by hand 手工缝制")]),
    H("sound", [("sew", "/səʊ/", "缝"), ("so", "/səʊ/", "所以"), ("sow", "/səʊ/", "播种")], True, "sew 与 so、sow 读音相同。"),
    F("forms", "w|sew|缝; ing|sewing|缝纫; pp|sewn|过去分词之一; m|sewing machine|缝纫机", "w>ing|+ing; w>pp|过去分词; ing>m|合成"),
], [(0, "sew", 0), (1, "sound", 0), (2, "forms", 3), (3, "sew", 1), (4, "sew", 1)], emblem="needle",
    d=[("sewing", "缝纫"), ("sewn", "过去分词")])

W("v000207", [
    M("parts", "federation", [("federate", "root", "联合起来"), ("-ion", "suffix", "名词")],
      [("federate", "federate 组成联邦"), ("federation", "federate + ion：联合组织", "ion")]),
    F("fam", "w|federation|联邦；联合会; al|federal|联邦的; con|confederation|邦联；联盟", "w>al|形容词; w>con|相关"),
    A("unite", "unite", title="sports federation 体育联合会", top="federation", members="成员 A;成员 B;成员 C;成员 D"),
], [(0, "unite", 0), (1, "parts", 1), (2, "fam", 2), (3, "unite", 1), (4, "unite", 1)], emblem="building")

W("v000208", [
    T("fam", "empire", "帝国", [("emperor", "皇帝"), ("imperial", "帝国的；皇帝的"), ("imperialism", "帝国主义")]),
    O("palace", [
        m("palace", "palace", (0, 0, 0), "imperial palace 皇宫", "帝国 / 皇帝的建筑。"),
    ], [b(None), b("palace", "pulse", "imperial palace 皇宫")]),
], [(0, "palace", 0), (1, "fam", 2), (2, "fam", 3), (3, "palace", 1), (4, "palace", 1)], emblem="palace",
    d=[("imperialism", "帝国主义")])

W("v000209", [
    F("fam", "w|hormone|激素; al|hormonal|激素的; en|endocrine|内分泌的（不同词族）", "w>al|+al; w>en|相关但不同族"),
    A("sig", "signal", title="hormone 沿血液传递的化学信号", from_="腺体", to="器官"),
], [(0, "sig", 0), (1, "fam", 2), (2, "sig", 1), (3, "sig", 1)], emblem="heart",
    d=[("hormonal", "激素的")])

W("v000210", [
    O("house", [
        m("house", "house", (0, 0, -0.6), "haunted 闹鬼的", "反复出现的身影。"),
        m("ghost", "ghost", (1.4, 0.6, 0.6), "萦绕", "记忆一次又一次来扰。"),
    ], [b(None), b("ghost", "orbit", "一次又一次出现")], sky="#3c4a5c", ground="#5c6b5a"),
    F("forms", "w|haunt|萦绕；困扰; ed|haunted|闹鬼的；被困扰的; ing|haunting|挥之不去的", "w>ed|+ed; w>ing|+ing"),
    P(),
], [(0, "house", 0), (1, "house", 1), (2, "forms", 2), (3, "senses", 1), (4, "house", 1)], emblem="ghost",
    d=[("haunted", "闹鬼的；被困扰的"), ("haunting", "挥之不去的")])

W("v000211", [
    P(),
    O("cafe", [
        m("cafe", "house", (0, 0, -0.6), "favorite haunt", "常去的地方：人反复出现。"),
        m("sign", "signboard", (1.6, 0, 0.4), "CAFÉ", "最爱的咖啡馆。", text="CAFÉ"),
        m("p", "person", (-2, 0, 0.8), "常客", "一次又一次来这里。", s=0.8),
    ], [b(None), b("p", "pace", "favorite haunt 常去的地方")]),
], [(0, "senses", 0), (1, "cafe", 1)], emblem="house", intro=("cafe", 0))

W("v000212", [
    O("idea", [
        m("p", "person", (0, 0, 0), "脑海里的想法", "notion：对某事的理解或想法。"),
        m("bulb", "bulb", (0, 1.9, 0), "notion 观念", "脑海里产生的想法。", s=0.6),
    ], [b(None), b("bulb", "pop", "notion of ……的观念")]),
    F("rel", "w|notion|观念；想法; al|notional|概念上的；名义上的; idea|idea|宽泛近义词", "w>al|+al; w>idea|近义"),
    H("spell", [("notion", "/ˈnəʊʃn/", "观念"), ("nation", "/ˈneɪʃn/", "国家")], False, "拼写接近，读音和意思都不同。"),
], [(0, "idea", 0), (1, "idea", 1), (2, "rel", 2), (3, "spell", 0), (4, "idea", 1)], emblem="bulb",
    d=[("notional", "概念上的；名义上的")])

W("v000213", [
    O("wit", [
        m("face", "face", (0, 0, 0), "quick wit 机智", "头脑反应快、言辞风趣。", mood="grin"),
        m("bulb", "bulb", (1.2, 1.6, 0), "反应快", "机智：头脑反应。", s=0.5),
    ], [b(None), b("bulb", "pulse", "头脑反应")]),
    F("fam", "w|wit|机智；风趣; ty|witty|言辞风趣的; s|wits|应变能力；理智; less|witless|愚蠢的", "w>ty|+ty; w>s|复数; w>less|+less"),
    P(),
], [(0, "wit", 0), (1, "wit", 1), (2, "fam", 3), (3, "senses", 1), (4, "wit", 1)], emblem="bulb",
    d=[("witty", "言辞风趣的"), ("witless", "愚蠢的")])

W("v000214", [
    P(),
    O("end", [
        m("face", "face", (0, 0, 0), "at one's wits' end", "办法用尽，束手无策。", mood="frown"),
    ], [b(None), b("face", "shake", "at one's wits' end 束手无策")]),
], [(0, "senses", 0), (1, "end", 1)], emblem="face", intro=("end", 0))

W("v000215", [
    T("fam", "fract- / frag-", "分开", [("fracture", "断裂"), ("fragment", "碎片"), ("fraction", "分数；小部分"), ("fractional", "分数的；很小的")]),
    A("pie", "pie", title="fraction 分数；小部分", frac="1/8", note="a fraction of 一小部分"),
], [(0, "pie", 0), (1, "fam", 2), (2, "pie", 1), (3, "fam", 4), (4, "pie", 1)], emblem="chart",
    d=[("fractional", "分数的；很小的")])

W("v000216", [
    O("raw", [
        m("rock", "sandpile", (-1.2, 0, 0), "未经加工", "尚未精制的材料。", color="#6c584c"),
        m("pump", "oilpump", (1.2, 0, -0.4), "crude oil 原油", "未经提炼的石油。"),
    ], [b(None), b("rock", "pulse", "尚未精制"), b("pump", "pump", "crude oil 原油")]),
    F("ph", "w|crude|粗糙的；原油; oil|crude oil|原油; ly|crudely|粗糙地; ref|refined|精制的（相对）", "w>oil|搭配; w>ly|+ly; w>ref|反义"),
], [(0, "raw", 1), (1, "raw", 1), (2, "ph", 3), (3, "raw", 2), (4, "raw", 1)], emblem="oilpump",
    d=[("crudely", "粗糙地")])

W("v000217", [
    P(),
    O("oil", [
        m("pump", "oilpump", (0, 0, 0), "crude oil 原油", "刚抽出来、未经提炼的石油。", s=1.2),
        m("drum", "oildrum", (2, 0, 0.6), "一桶原油", "装桶的原油。", s=0.8),
    ], [b(None), b("pump", "pump", "crude oil 原油")], ground="#d9c48f"),
], [(0, "senses", 0), (1, "oil", 1)], emblem="oilpump", intro=("oil", 0))

W("v000218", [
    O("rot", [
        m("planks", "planks", (-1, 0, 0), "受潮的木板", "长期受潮，一点点发软。", s=0.8),
        m("tooth", "tooth", (1.4, 0, 0), "tooth decay 蛀牙", "牙齿慢慢被蛀坏。", decay=True),
    ], [b(None), b("planks", "squash", "状态慢慢变坏"), b("tooth", "pulse", "tooth decay 蛀牙")]),
    F("rel", "w|decay|腐烂；衰败; ing|decaying|正在腐坏的; dc|decompose|分解", "w>ing|+ing; w>dc|相关"),
    P(),
], [(0, "rot", 1), (1, "senses", 1), (2, "rel", 2), (3, "rot", 1), (4, "rot", 2)], emblem="tooth",
    d=[("decaying", "正在腐坏的")])

W("v000219", [
    P(),
    A("down", "curb", title="decay over time 随时间衰败", line="状态", flat="慢慢衰退"),
], [(0, "senses", 0), (1, "down", 0)], emblem="tooth", intro=("down", 0))

W("v000220", [
    O("morning", [
        m("grass", "grass", (0, 0, 0), "frost 霜", "清晨草叶上薄薄的冰晶。", s=1.4, frost=True),
    ], [b(None), b("grass", "pulse", "heavy frost 严重霜冻")], ground="#d8e2dc", sky="#cfe8ff"),
    F("fam", "w|frost|霜；霜冻; y|frosty|结霜的；冷淡的; de|defrost|除霜；解冻", "w>y|+y; w>de|de- 去除"),
], [(0, "morning", 0), (1, "fam", 2), (2, "morning", 1), (3, "morning", 1)], emblem="grass",
    d=[("frosty", "结霜的；冷淡的"), ("defrost", "除霜；解冻")])

W("v000221", [
    T("fam", "inhabit", "居住", [("inhabitant", "居民"), ("habitat", "栖息地")]),
    R("rel", "habitat", "栖息地", contrast=[("ecosystem", "生态系统")]),
    O("wet", [
        m("pond", "pond", (0, 0, 0), "湿地", "某个物种通常生活的环境。", s=1.3),
        m("reeds", "reeds", (-1.4, 0, -0.6), "", "湿地的芦苇。"),
        m("bird", "bird", (0.6, 0.3, 0.4), "水鸟", "在湿地觅食和筑巢。", color="#f8f9fa"),
    ], [b(None), b("bird", "bounce", "natural habitat 自然栖息地")], ground="#7ea35b"),
], [(0, "wet", 0), (1, "fam", 2), (2, "rel", 0), (3, "wet", 1), (4, "wet", 1)], emblem="reeds")

W("v000222", [
    O("marsh", [
        m("pond", "pond", (0, 0, 0), "浅水", "常有浅水。", s=1.4),
        m("reeds", "reeds", (-1, 0, -0.4), "marsh 沼泽", "浅水和草本植物的湿地。"),
        m("reeds2", "reeds", (1.2, 0, 0.4), "", "成片草茎。", s=0.8),
    ], [b(None), b("reeds", "pulse", "marshy 泥泞的"), b(None, None, "salt marsh 盐沼：潮水 + 草茎")], ground="#6b8f4e"),
    R("rel", "marsh", "沼泽", related=[("marshy", "沼泽状的"), ("wetland", "更广泛的湿地")]),
], [(0, "marsh", 0), (1, "marsh", 1), (2, "rel", 0), (3, "marsh", 2), (4, "marsh", 2)], emblem="reeds",
    d=[("marshy", "泥泞的；沼泽状的")])

W("v000223", [
    O("ridge", [
        m("mtn", "mountain", (-0.8, 0, -0.6), "mountain ridge 山脊", "长而突出的脊线。"),
        m("house", "house", (1.8, 0, 0.8), "roof ridge 屋脊", "屋顶的脊线。", s=0.6),
    ], [b(None), b("mtn", "pulse", "长而突出的脊线"), b("house", "pulse", "roof ridge 屋脊")]),
    F("ph", "w|ridge|山脊; m|mountain ridge|山脊; r|roof ridge|屋脊; ed|ridged|有凸起纹路的", "w>m|山; w>r|屋顶; w>ed|+d"),
], [(0, "ridge", 0), (1, "ridge", 1), (2, "ph", 3), (3, "ridge", 1), (4, "ridge", 1)], emblem="mountain",
    d=[("ridged", "有凸起纹路的")])

W("v000224", [
    O("v", [
        m("volcano", "volcano", (0, 0, 0), "active volcano 活火山", "岩浆从山口喷出。", s=1.3),
    ], [b(None), b("volcano", "erupt", "火神 · 岩浆 · 山口")]),
    T("fam", "Vulcan", "罗马火神", [("volcano", "火山"), ("volcanic", "火山的"), ("volcanology", "火山学")]),
], [(0, "v", 0), (1, "fam", 1), (2, "fam", 3), (3, "v", 1), (4, "v", 1)], emblem="volcano",
    d=[("volcanic", "火山的"), ("volcanology", "火山学")])

W("v000225", [
    O("choir", [
        m("a", "person", (-1.2, 0, 0), "合唱", "chorus：合唱团或齐声。", color="#7b2cbf"),
        m("b", "person", (0, 0, -0.3), "", "合唱团成员。", color="#7b2cbf"),
        m("c", "person", (1.2, 0, 0), "", "合唱团成员。", color="#7b2cbf"),
    ], [b(None), b(None, "sing", "sing the chorus 唱副歌")]),
    F("fam", "w|chorus|合唱；副歌; al|choral|合唱的; ch|choir|合唱团", "w>al|形容词; w>ch|相关"),
], [(0, "choir", 0), (1, "choir", 1), (2, "fam", 2)], emblem="person")

W("v000226", [
    P(),
    O("agree", [
        m("a", "person", (-1, 0, 0), "chorus in agreement", "齐声表示赞同。", color="#2a9d8f"),
        m("b", "person", (0, 0, -0.3), "", "一起说。", color="#2a9d8f"),
        m("c", "person", (1, 0, 0), "", "一起说。", color="#2a9d8f"),
    ], [b(None), b(None, "sing", "chorus in agreement 齐声赞同")]),
], [(0, "senses", 0), (1, "agree", 1)], emblem="person", intro=("agree", 0))

W("v000227", [
    T("fam", "holy", "神圣的", [("holiness", "神圣"), ("unholy", "不神圣的"), ("holiday", "holy day 假日")]),
    R("rel", "holy", "神圣的", synonym=[("sacred", "神圣的")]),
    O("temple", [
        m("temple", "temple", (0, 0, -0.6), "holy place 圣地", "进入圣地时人们会放低声音。"),
        m("p", "person", (0, 0, 1.6), "放低声音", "安静地走进圣地。", s=0.8, r=3.14),
    ], [b(None), b("p", "approach", "holy place 圣地")]),
], [(0, "temple", 0), (1, "fam", 3), (2, "rel", 0), (3, "temple", 1), (4, "temple", 1)], emblem="temple",
    d=[("holiness", "神圣"), ("unholy", "不神圣的")])

W("v000228", [
    M("parts", "Marxist", [("Marx", "root", "马克思（人名）"), ("-ist", "suffix", "信奉者；与之有关的")],
      [("Marx", "人名 Marx"), ("Marxist", "Marx + ist", "ist"), ("Marxism", "马克思主义", "ism")]),
    F("fam", "w|Marx|; ist|Marxist|马克思主义的；…者; ism|Marxism|马克思主义; ian|Marxian|与马克思思想有关的", "w>ist|-ist; w>ism|-ism; w>ian|-ian"),
    O("books", [
        m("book", "book", (0, 0, 0), "Marxist theory", "马克思主义理论。", s=1.4),
    ], [b(None), b("book", "pulse", "Marxist theory 马克思主义理论")]),
], [(0, "books", 0), (1, "parts", 1), (2, "parts", 1), (3, "fam", 3), (4, "books", 1)], emblem="book",
    d=[("Marxism", "马克思主义"), ("Marxian", "与马克思思想有关的")])

W("v000229", [
    P(),
    O("p", [
        m("p", "person", (-0.6, 0, 0), "a committed Marxist", "坚定的马克思主义者。", s=1.2, color="#9d0208"),
        m("book", "book", (1, 0, 0.6), "理论著作", "信奉的学说。", s=0.7),
    ], [b(None), b("p", "pulse", "a committed Marxist")]),
], [(0, "senses", 0), (1, "p", 1)], emblem="book", intro=("p", 0))

W("v000230", [
    O("saint", [
        m("saint", "person", (0, 0, 0), "saint 圣徒", "头顶光环的圣徒。", s=1.2, color="#f8f9fa", halo=True),
    ], [b(None), b("saint", "rise", "patron saint 守护圣人")]),
    F("fam", "w|saint|圣徒; hood|sainthood|圣徒身份; ly|saintly|像圣徒一样的; pat|patron saint|守护圣人", "w>hood|+hood; w>ly|+ly; w>pat|搭配"),
    R("rel", "saint", "圣徒", contrast=[("holy", "神圣的（地方）"), ("sacred", "神圣的")]),
], [(0, "saint", 0), (1, "fam", 2), (2, "saint", 1), (3, "rel", 0), (4, "saint", 1)], emblem="person",
    d=[("sainthood", "圣徒身份"), ("saintly", "像圣徒一样的")])

W("v000231", [
    O("two", [
        m("light", "bulb", (-1, 0, 0), "light bulb 灯泡", "装进灯座的圆鼓鼓的灯泡。", s=1.2),
        m("tulip", "tulipbulb", (1.2, 0, 0), "tulip bulb 球茎", "埋进土里的球茎。"),
    ], [b(None), b(None, "pulse", "圆鼓鼓的形状"), b("tulip", "grow", "装进灯座 vs 埋进土里")]),
    F("ph", "w|bulb|灯泡；球茎; l|light bulb|灯泡; t|tulip bulb|郁金香球茎; ous|bulbous|圆鼓形的", "w>l|灯; w>t|花; w>ous|+ous"),
], [(0, "two", 0), (1, "two", 1), (2, "ph", 3), (3, "two", 2), (4, "two", 0)], emblem="bulb",
    d=[("bulbous", "圆鼓形的")])

W("v000232", [
    P(),
    O("soil", [
        m("tulip", "tulipbulb", (0, 0, 0), "flower bulb 花卉球茎", "埋进土里，春天开花。", s=1.3),
    ], [b(None), b("tulip", "grow", "flower bulb 花卉球茎")], ground="#8d6e4a"),
], [(0, "senses", 0), (1, "soil", 1)], emblem="tulipbulb", intro=("soil", 0))

W("v000233", [
    O("coil", [
        m("coil", "coil", (0, 0, 0), "heating coil 加热线圈", "一圈一圈绕起的形状。", s=1.2),
    ], [b(None), b("coil", "coil", "把直线变成圈")]),
    P(),
    F("rel", "w|coil|线圈；盘绕; re|recoil|退缩；反冲; un|uncoil|把卷绕解开", "w>re|相关; w>un|un- 反向"),
], [(0, "coil", 0), (1, "coil", 1), (2, "senses", 1), (3, "rel", 2), (4, "coil", 1), (5, "coil", 0)], emblem="coil")

W("v000234", [
    P(),
    O("cable", [
        m("coil", "coil", (0, 0, 0), "coil a cable", "把电缆盘起来。", s=1.2, color="#222222"),
    ], [b(None), b("coil", "coil", "coil a cable 把电缆盘起来")]),
], [(0, "senses", 0), (1, "cable", 1)], emblem="coil", intro=("cable", 0))

W("v000235", [
    O("poles", [
        m("util", "utilitypole", (-1.2, 0, 0), "utility pole 电线杆", "竖立的杆柱。"),
        m("flag", "flag", (1.2, 0, 0), "flagpole 旗杆", "挂旗的杆。"),
    ], [b(None), b("util", "pulse", "pole 杆；柱")]),
    O("earth", [
        m("earth", "globe", (0, 0, 0), "the North Pole 北极", "地球两极：polar 极地的。", s=1.2),
    ], [b(None), b("earth", "spin", "the North Pole 北极")]),
    P(),
], [(0, "poles", 1), (1, "poles", 1), (2, "earth", 1), (3, "senses", 2)], emblem="utilitypole",
    d=[("polar", "极地的")])

W("v000236", [
    P(),
    O("earth", [
        m("earth", "globe", (0, 0, 0), "North Pole 北极", "地球的地极。", s=1.3),
        m("flag", "flag", (0, 2.3, 0), "北极点", "地轴最北端。", s=0.4),
    ], [b(None), b("earth", "spin", "North Pole 北极")], sky="#dbe9f6", ground="#f1f5f9"),
], [(0, "senses", 0), (1, "earth", 1)], emblem="globe", intro=("earth", 0))

W("v000237", [
    O("court", [
        m("net", "net", (0, 0, 0), "隔网", "隔网打带羽毛的球。"),
        m("a", "person", (-2, 0, 0), "", "运动员。", color="#d62828"),
        m("b", "person", (2, 0, 0), "", "运动员。", color="#1d3557"),
        m("shuttle", "shuttlecock", (0, 1.8, 0), "shuttlecock 羽毛球", "带羽毛的球。"),
        m("rk", "racket", (-1.6, 0.9, 0.3), "racquet 球拍", "羽毛球拍。", s=0.8),
    ], [b(None), b("shuttle", "volley", "play badminton 打羽毛球")], ground="#5e9e4a"),
    F("name", "pl|Badminton|英格兰地名; w|badminton|羽毛球运动", "pl>w|地名 → 运动名"),
    R("rel", "badminton", "羽毛球运动", related=[("racquet", "球拍"), ("shuttlecock", "羽毛球")]),
], [(0, "court", 0), (1, "name", 1), (2, "rel", 0), (3, "court", 1), (4, "court", 1)], emblem="shuttlecock")

W("v000238", [
    O("jump", [
        m("p", "person", (-1.6, 0, 0), "leap 跳跃", "跳过一段距离。"),
        m("fence", "fence", (0, 0, 0), "leap over 跳过……", "跳过障碍。", s=0.6),
    ], [b(None), b("p", "jump", "跳过一段距离")], act=True),
    F("forms", "w|leap|跳跃; t|leapt / leaped|过去式; yr|leap year|闰年", "w>t|两种过去式; w>yr|固定词组"),
    P(),
], [(0, "jump", 1), (1, "jump", 1), (2, "forms", 2), (3, "senses", 1), (4, "jump", 1)], emblem="fence",
    d=[("leapt", "过去式"), ("leaped", "过去式")])

W("v000239", [
    P(),
    A("leap", "leap", title="a major leap 重大飞跃", before="之前", after="飞跃之后"),
], [(0, "senses", 0), (1, "leap", 0)], emblem="fence", intro=("leap", 0))

W("v000240", [
    O("towel", [
        m("towel", "towel", (0, 0, 0), "twist 拧", "拧毛巾：扭转的动作。"),
    ], [b(None), b("towel", "wring", "扭转的动作")]),
    F("forms", "w|twist|扭；拧; ed|twisted|扭曲的; pl|plot twist|剧情反转", "w>ed|+ed; w>pl|名词"),
    A("plot", "turn", title="plot twist 剧情反转", start="剧情", end="反转结局"),
], [(0, "towel", 0), (1, "plot", 0), (2, "forms", 2), (3, "towel", 1), (4, "towel", 1)], emblem="towel",
    d=[("twisted", "扭曲的")])

W("v000241", [
    P(),
    A("plot", "turn", title="a surprising twist 令人意外的转折", start="故事走向", end="意外转折"),
], [(0, "senses", 0), (1, "plot", 0)], emblem="towel", intro=("plot", 0))

W("v000242", [
    O("harvest", [
        m("wheat", "wheat", (0.8, 0, 0), "成熟的庄稼", "成熟后才能收割。", s=1.2),
        m("reaper", "person", (-1, 0, 0.4), "reaper 收割者", "收割劳动成果。", color="#bc6c25"),
        m("sickle", "sickle", (-0.5, 0.9, 0.6), "镰刀", "收割工具。", s=0.6),
    ], [b(None), b("sickle", "swing", "reap the benefits 获得益处")], ground="#c9b27a"),
    F("rel", "w|reap|收割；获得; er|reaper|收割者; hv|harvest|收获", "w>er|+er; w>hv|近义"),
], [(0, "harvest", 0), (1, "harvest", 1), (2, "rel", 2), (3, "harvest", 1), (4, "harvest", 1)], emblem="sickle",
    d=[("reaper", "收割者")])

W("v000243", [
    O("power", [
        m("main", "factory", (-1.4, 0, -0.4), "主设备", "主设备。", s=0.7),
        m("aux", "generator", (1.4, 0, 0.4), "auxiliary power 辅助电源", "主设备旁提供支持的设备。"),
    ], [b(None), b("aux", "pulse", "辅助 · 备用")]),
    F("ph", "w|auxiliary|辅助的; v|auxiliary verb|助动词; p|auxiliary power|辅助电源; bk|backup|后备（对比）", "w>v|语法; w>p|电力; w>bk|对比"),
    P(),
], [(0, "power", 0), (1, "power", 1), (2, "ph", 2), (3, "ph", 3), (4, "power", 1), (5, "senses", 0)], emblem="generator")

W("v000244", [
    P(),
    O("unit", [
        m("aux", "generator", (0, 0, 0), "an auxiliary unit", "辅助装置。", s=1.2),
    ], [b(None), b("aux", "pulse", "an auxiliary unit 辅助装置")]),
], [(0, "senses", 0), (1, "unit", 1)], emblem="generator", intro=("unit", 0))

W("v000245", [
    A("cause", "cause", title="thereby 从而", cause="按下节能键", effect="降低耗电", word="thereby"),
    M("parts", "thereby", [("there", "root", "那"), ("by", "root", "由")], [("thereby", "there + by：由那一做法")]),
    F("cmp", "a|thereby|从而（+ doing）; b|therefore|因此（逻辑结果）", "a>b|对比"),
], [(0, "cause", 0), (1, "parts", 0), (2, "cmp", 1), (3, "cause", 1), (4, "cause", 1)], emblem="bulb")

W("v000246", [
    A("cause", "cause", title="therefore 因此；所以", cause="前句：原因", effect="后句：判断", word="therefore"),
    R("rel", "therefore", "因此", synonym=[("consequently", "结果是"), ("thus", "因此")]),
], [(0, "cause", 0), (1, "cause", 1), (2, "rel", 0), (3, "cause", 1), (4, "cause", 1)], emblem="chart")

W("v000247", [
    O("inn", [
        m("inn", "house", (0, 0, -0.6), "country inn 乡村旅馆", "乡间路旁可留宿的小店。"),
        m("sign", "signboard", (1.8, 0, 0.6), "INN", "小旅馆招牌。", text="INN"),
        m("keeper", "person", (-1.6, 0, 0.6), "innkeeper 旅店老板", "经营小旅馆的人。", s=0.9),
    ], [b(None), b("sign", "pulse", "innkeeper · guesthouse")], ground="#9cbf6b"),
    H("spell", [("inn", "/ɪn/", "小旅馆"), ("in", "/ɪn/", "在……里")], True, "读音相同，拼写多一个 n。"),
], [(0, "inn", 1), (1, "spell", 0), (2, "inn", 0), (3, "inn", 1)], emblem="house",
    d=[("innkeeper", "旅店老板")])

W("v000248", [
    T("fam", "deviate", "偏离", [("deviation", "偏离；偏差"), ("deviance", "越轨行为")]),
    A("line", "deviate", title="deviance 偏离规范", norm="社会规范", off="偏离"),
], [(0, "line", 0), (1, "fam", 2), (2, "line", 1), (3, "line", 1)], emblem="chart",
    d=[("deviation", "偏离；偏差")])

W("v000249", [
    O("court", [
        m("scales", "justice", (0, 0, -0.6), "法院", "司法上的保释，不等于无罪。"),
        m("doc", "document", (1.4, 0.3, 0.4), "bail bond", "保释担保。", s=0.6),
        m("p", "person", (-1.4, 0, 0.6), "获准保释", "be released on bail。"),
    ], [b(None), b("p", "slide", "be released on bail 获准保释")]),
    A("out", "rescue", title="bail out 救出困境", who="陷入困境", help="bailout 纾困"),
    P(),
], [(0, "court", 0), (1, "court", 1), (2, "out", 0), (3, "out", 1), (4, "senses", 1), (5, "court", 1)], emblem="justice",
    d=[("bailout", "纾困")])

W("v000250", [
    P(),
    A("out", "rescue", title="bail someone out", who="某人", help="保释 / 帮助脱困"),
], [(0, "senses", 0), (1, "out", 0), (2, "out", 1)], emblem="justice", intro=("out", 0))
