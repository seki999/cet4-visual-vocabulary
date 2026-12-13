from visual_dsl import *  # noqa: F401,F403

W("v000101", [
    O("hair", [
        m("a", "person", (-1, 0, 0), "blonde hair 金色头发", "形容词：描述头发金黄。", s=1.2, hair="#f2d16b", long=True, color="#e76f51"),
        m("b", "person", (1, 0, 0), "brunette 深色头发", "深色头发的女性。", s=1.2, hair="#4a2c1a", long=True, color="#2a9d8f"),
    ], [b(None), b("a", "pulse", "先描述 hair"), b("b", None, "brunette 深色头发")]),
    P(),
], [(0, "hair", 1), (1, "senses", 1), (2, "senses", 0), (3, "hair", 2), (4, "hair", 1), (5, "hair", 1)], emblem="person")

W("v000102", [
    P(),
    O("woman", [
        m("a", "person", (0, 0, 0), "a blonde woman", "名词：金发女子。", s=1.4, hair="#f2d16b", long=True, color="#b5179e"),
    ], [b(None), b("a", "spin", "a blonde woman 金发女子")]),
], [(0, "senses", 0), (1, "woman", 1)], emblem="person", intro=("woman", 0))

W("v000103", [
    O("group", [
        m("a", "person", (-1.2, 0, 0), "一起行动的一群人", "gang：一群人。", color="#3a3a3a"),
        m("b", "person", (0, 0, -0.4), "", "成员。", color="#5a5a5a"),
        m("c", "person", (1.2, 0, 0), "", "成员。", color="#3a3a3a"),
        m("d", "person", (0.4, 0, 1), "gang member", "团伙成员。", s=0.9, color="#6c757d"),
    ], [b(None), b(None, "bounce", "朋友口中的 the gang"), b("d", "pulse", "street gang 街头帮派")]),
    R("rel", "gang", "帮派；一群人", related=[("gang member", "团伙成员"), ("crew", "一班人")]),
], [(0, "group", 0), (1, "group", 1), (2, "rel", 0), (3, "group", 2), (4, "group", 2)], emblem="person")

W("v000104", [
    O("story", [
        m("book", "book", (0, 0, 0.4), "the heroine of the story", "故事的女主角。"),
        m("her", "person", (0, 0, -0.6), "heroine 女英雄", "与 hero 联记。", s=1.2, hair="#4a2c1a", long=True, color="#d62828"),
    ], [b(None), b("her", "rise", "故事的女主角")]),
    F("fam", "h|hero|英雄; ine|heroine|女英雄；女主角; ic|heroic|英勇的; ism|heroism|英雄行为", "h>ine|+ine; h>ic|+ic; h>ism|+ism"),
    H("spell", [("heroine", "/ˈherəʊɪn/", "女英雄；女主角"), ("heroin", "/ˈherəʊɪn/", "海洛因")], True, "拼写接近、读音相同，根据语境辨义。"),
], [(0, "story", 0), (1, "story", 1), (2, "fam", 3), (3, "spell", 0)], emblem="book",
    d=[("heroic", "英勇的"), ("heroism", "英雄行为")])

W("v000105", [
    O("shop", [
        m("lad", "person", (0.8, 0, 0), "young lad 小伙子", "年轻店员：非正式称呼。", hair="#6b4226", color="#2a9d8f"),
        m("man", "person", (-1, 0, 0), "热情招呼", "有人热情地招呼他。", s=1.1, color="#6c757d"),
    ], [b(None), b("man", "swing", "热情地招呼年轻店员")]),
    R("rel", "lad", "小伙子", related=[("lass", "姑娘（地区用语）"), ("kid", "较通用口语")]),
], [(0, "shop", 0), (1, "shop", 0), (2, "rel", 0), (3, "shop", 1), (4, "shop", 0)], emblem="person")

W("v000106", [
    O("north", [
        m("lass", "person", (0, 0, 0), "young lass 姑娘", "苏格兰和英格兰北部的称呼。", s=1.2, hair="#c1440e", long=True, color="#457b9d"),
        m("hill", "pine", (-2, 0, -1), "苏格兰高地", "地域色彩：苏格兰 / 北英格兰。"),
    ], [b(None), b("lass", "pulse", "地域 + 口语色彩")], ground="#7ea35b"),
    R("rel", "lass", "姑娘", related=[("lad", "男孩；小伙子"), ("young woman", "更通用的说法")]),
], [(0, "north", 0), (1, "north", 1), (2, "rel", 0), (3, "north", 1), (4, "north", 0)], emblem="person")

W("v000107", [
    P(),
    O("ship", [
        m("ship", "ship", (0, 0, 0), "maiden voyage 首航", "形容词：第一次的航行。", s=1.2),
        m("sea", "sea", (0, 0, 0), "", "海面。"),
        m("flags", "bunting", (0, 2.6, 0), "首航庆祝", "第一次出航。", s=0.7),
    ], [b(None), b("ship", "sail", "maiden = 第一次")], sky="#9fd3f2"),
    F("fam", "w|maiden|少女；首次的; hood|maidenhood|少女时期; ina|inaugural|首次的（相关）", "w>hood|+hood; w>ina|相关词"),
    O("girl", [
        m("m", "person", (0, 0, 0), "young maiden", "文学语境中的少女。", s=1.2, hair="#f2d16b", long=True, color="#f4acb7"),
        m("book", "book", (1.4, 0, 0.6), "旧式 / 文学", "多见于旧式或文学作品。", s=0.6),
    ], [b(None), b("m", "pulse", "young maiden 年轻少女")]),
], [(0, "senses", 0), (1, "girl", 1), (2, "ship", 1), (3, "fam", 2), (4, "senses", 2), (5, "girl", 1)], emblem="ship",
    d=[("maidenhood", "少女时期")])

W("v000108", [
    P(),
    O("ship", [
        m("ship", "ship", (0, 0, 0), "maiden voyage 首航", "新船的第一次航行。", s=1.3),
        m("sea", "sea", (0, 0, 0), "", "海面。"),
    ], [b(None), b("ship", "sail", "maiden voyage 首航")], sky="#9fd3f2"),
], [(0, "senses", 0), (1, "ship", 1)], emblem="ship", intro=("ship", 0))

W("v000109", [
    F("forms", "w|widow|寡妇（女性）; er|widower|鳏夫（男性）; ed|widowed|丧偶的", "w>er|+er 男性; w>ed|+ed"),
    O("mem", [
        m("w", "person", (0, 0, 0), "widow 遗孀", "配偶去世的女性，不是泛指单身。", s=1.1, hair="#9e9e9e", long=True, color="#343a40"),
        m("f", "flower", (1.2, 0, 0.4), "悼念", "war widow：战争遗孀。", s=0.8),
    ], [b(None), b("w", None, "配偶去世")]),
], [(0, "mem", 0), (1, "forms", 2), (2, "mem", 1), (3, "mem", 1)], emblem="flower",
    d=[("widower", "鳏夫"), ("widowed", "丧偶的")])

W("v000110", [
    M("parts", "interpersonal", [("inter-", "prefix", "相互之间"), ("personal", "root", "与人有关")],
      [("personal", "personal 与人有关"), ("interpersonal", "inter + personal：人与人之间的", "inter")]),
    F("rel", "in|inter-|相互之间; nat|international|国际间的; act|interaction|互动; ip|interpersonal|人际的", "in>nat|+ national; in>act|+ action; in>ip|+ personal"),
    A("talk", "network", title="interpersonal skills 人际交往能力", a="沟通", b="反馈", c="化解分歧"),
], [(0, "talk", 0), (1, "parts", 1), (2, "rel", 3), (3, "talk", 1), (4, "talk", 1)], emblem="person")

W("v000111", [
    T("fam", "defic-", "不足", [("deficient", "不足的"), ("deficiency", "缺乏"), ("deficit", "赤字；不足")]),
    A("short", "shortfall", title="deficient in 缺乏……", need="所需量", have="实际摄入"),
], [(0, "short", 0), (1, "fam", 3), (2, "short", 0), (3, "short", 1), (4, "short", 1)], emblem="chart",
    d=[("deficiency", "缺乏"), ("deficit", "赤字；不足")])

W("v000112", [
    A("boom", "sound", title="bang 砰的一声", source="BANG!", level="音量"),
    P(),
    R("rel", "bang", "巨响；猛敲", related=[("slam", "砰然关上"), ("knock", "敲击")]),
    O("door", [
        m("door", "door", (0, 0, 0), "with a bang", "门砰地一声关上。"),
    ], [b(None), b("door", "shake", "with a bang 砰的一声")]),
], [(0, "boom", 0), (1, "boom", 0), (2, "senses", 1), (3, "rel", 0), (4, "door", 1)], emblem="door")

W("v000113", [
    P(),
    O("door", [
        m("door", "door", (0.6, 0, 0), "bang on the door", "猛敲门。"),
        m("p", "person", (-0.8, 0, 0.6), "敲门的人", "用拳头砰砰地敲。", r=1.2),
    ], [b(None), b("door", "shake", "bang on the door 猛敲门")]),
], [(0, "senses", 0), (1, "door", 1)], emblem="door", intro=("door", 0))

W("v000114", [
    O("street", [
        m("road", "road", (0, 0, 0), "主街", "庆祝队伍经过主街。"),
        m("a", "person", (-2.2, 0, 0), "列队前进", "parade：队伍列队前进。", color="#1d3557"),
        m("b", "person", (-1.4, 0, 0), "", "队伍成员。", color="#1d3557"),
        m("c", "person", (-0.6, 0, 0), "", "队伍成员。", color="#1d3557"),
        m("drum", "drum", (0.4, 0, 0), "鼓手", "military parade：阅兵式。", s=0.6),
        m("flags", "bunting", (0, 2.6, -1), "庆祝", "庆祝游行。", s=0.8),
    ], [b(None), b(None, "slide", "队伍列队经过主街")]),
    P(),
    R("rel", "parade", "游行", related=[("procession", "有序行进的队伍"), ("march", "行进")]),
], [(0, "street", 0), (1, "senses", 1), (2, "rel", 0), (3, "street", 1), (4, "street", 1)], emblem="drum")

W("v000115", [
    P(),
    O("street", [
        m("road", "road", (0, 0, 0), "parade through the town", "列队经过城镇。"),
        m("a", "person", (-2.2, 0, 0), "列队行进", "parade through 列队经过。", color="#d62828"),
        m("b", "person", (-1.4, 0, 0), "", "队伍成员。", color="#d62828"),
        m("c", "person", (-0.6, 0, 0), "", "队伍成员。", color="#d62828"),
    ], [b(None), b(None, "slide", "parade through 列队经过……")]),
], [(0, "senses", 0), (1, "street", 1)], emblem="drum", intro=("street", 0))

W("v000116", [
    T("fam", "proceed", "前进", [("process", "过程"), ("procession", "行列；游行队伍", "-ion 名词")]),
    O("line", [
        m("path", "path", (0, 0, 0), "依次经过", "队伍沿路依次经过。", r=1.57, s=1.4),
        m("a", "person", (-2, 0, 0), "", "参加仪式的人。", color="#343a40"),
        m("b", "person", (-1.2, 0, 0), "排成一列", "procession：一个队伍依次经过。", color="#343a40"),
        m("c", "person", (-0.4, 0, 0), "", "参加仪式的人。", color="#343a40"),
        m("d", "person", (0.4, 0, 0), "", "参加仪式的人。", color="#343a40"),
    ], [b(None), b(None, "slide", "排成一列慢慢经过")]),
], [(0, "line", 0), (1, "fam", 2), (2, "line", 1), (3, "line", 1), (4, "line", 1)], emblem="path")

W("v000117", [
    O("street", [
        m("fire", "flame", (0, 0, -0.8), "骚乱", "riot：集体骚乱。"),
        m("a", "person", (-1.4, 0, 0.4), "rioter 参与者", "参与骚乱的人。", color="#6c757d"),
        m("b", "person", (1.4, 0, 0.4), "", "参与骚乱的人。", color="#495057"),
    ], [b(None), b(None, "shake", "集体骚乱")]),
    F("n", "w|riot|暴乱；骚乱; er|rioter|参与者; ing|rioting|骚乱行为", "w>er|+er 人; w>ing|+ing 行为"),
    R("rel", "riot", "骚乱", contrast=[("peaceful protest", "和平抗议")]),
    P(),
], [(0, "street", 0), (1, "street", 1), (2, "n", 2), (3, "rel", 0), (4, "n", 2), (5, "senses", 0)], emblem="flame",
    d=[("rioter", "参与者"), ("rioting", "骚乱行为")])

W("v000118", [
    P(),
    O("street", [
        m("road", "road", (0, 0, 0), "in the streets", "在街头。"),
        m("a", "person", (-1, 0, 0.4), "riot 骚乱", "riot in the streets 在街头骚乱。", color="#6c757d"),
        m("b", "person", (1, 0, 0.4), "", "参与骚乱的人。", color="#495057"),
        m("fire", "flame", (0, 0, -0.6), "", "街头起火。", s=0.7),
    ], [b(None), b(None, "shake", "riot in the streets 在街头骚乱")]),
], [(0, "senses", 0), (1, "street", 1)], emblem="flame", intro=("street", 0))

W("v000119", [
    O("castle", [
        m("castle", "castle", (0, 0, 0), "under siege 被围困", "城镇被包围。"),
        m("a", "person", (-2.4, 0, 0), "围攻者", "besiege：围攻。", color="#6c757d"),
        m("b", "person", (2.4, 0, 0), "", "围攻者。", color="#6c757d"),
        m("c", "person", (0, 0, 2.4), "", "围攻者。", color="#6c757d"),
    ], [b(None), b(None, "orbit", "包围：持续围困"), b("castle", "pulse", "出口被控制，补给进出困难")]),
    R("rel", "siege", "围攻", related=[("besiege", "围攻"), ("blockade", "封锁")]),
], [(0, "castle", 1), (1, "castle", 1), (2, "rel", 0), (3, "castle", 2), (4, "castle", 1)], emblem="castle")

W("v000120", [
    A("sharp", "sharp", title="acute 尖锐 → 急性的；严重的", pain="acute pain 剧痛", angle="acute angle 锐角"),
    F("forms", "w|acute|急性的；敏锐的; ang|acute angle|锐角; ly|acutely|强烈地；敏锐地", "w>ang|几何; w>ly|+ly"),
    R("rel", "acute", "急性的", antonym=[("chronic", "慢性的")]),
], [(0, "sharp", 0), (1, "sharp", 1), (2, "forms", 2), (3, "rel", 0), (4, "sharp", 0)], emblem="chart",
    d=[("acutely", "强烈地；敏锐地")])

W("v000121", [
    P(),
    A("sense", "sharp", title="acute awareness 敏锐意识", pain="敏锐：能穿透细节", angle="sharp 尖锐"),
], [(0, "senses", 0), (1, "sense", 1)], emblem="chart", intro=("sense", 0))

W("v000122", [
    M("parts", "fraudster", [("fraud", "root", "欺诈"), ("-ster", "suffix", "从事……的人")],
      [("fraud", "fraud 欺诈"), ("fraudster", "fraud + ster：实施诈骗的人", "ster")]),
    R("rel", "fraudster", "骗子", related=[("fraudulent", "欺诈性的"), ("scammer", "骗子")]),
    A("scam", "scam", title="online fraudster 网络诈骗犯", bank="伪装成银行", link="付款链接"),
], [(0, "scam", 0), (1, "parts", 1), (2, "rel", 0), (3, "scam", 1), (4, "scam", 1)], emblem="mailbox",
    d=[("fraudulent", "欺诈性的")])

W("v000123", [
    O("villa", [
        m("villa", "house", (0, 0, -0.6), "luxury villa 豪华别墅", "整栋带花园的房子。", pool=True),
        m("tree", "olive", (-2.2, 0, 0.4), "花园", "带花园的度假别墅。", s=0.8),
        m("guest", "person", (1.8, 0, 1.2), "旅客", "租下一整栋，而不是酒店客房。", s=0.8),
    ], [b(None), b("villa", "pulse", "holiday villa 度假别墅")], ground="#8fb36b", sky="#9fd3f2"),
], [(0, "villa", 0), (1, "villa", 1), (2, "villa", 1), (3, "villa", 1)], emblem="house")

W("v000124", [
    O("brag", [
        m("p", "person", (-0.6, 0, 0), "brag about 吹嘘", "反复炫耀自己的成绩。", s=1.1),
        m("cup", "cup", (0.8, 0, 0.3), "成绩", "被反复拿出来炫耀的奖杯。"),
        m("bored", "face", (2.2, 0, -0.6), "听的人", "听得不耐烦。", s=0.6, mood="frown"),
    ], [b(None), b("cup", "bounce", "反复炫耀")]),
    F("rel", "w|brag|吹嘘; ing|bragging|吹嘘; bo|boast|自夸；拥有令人自豪的", "w>ing|+g+ing; w>bo|近义"),
], [(0, "brag", 0), (1, "brag", 1), (2, "rel", 2), (3, "brag", 1), (4, "brag", 1)], emblem="cup",
    d=[("bragging", "吹嘘")])

W("v000125", [
    P(),
    F("forms", "w|prevail|获胜；盛行; ing|prevailing|流行的；占优势的; pv|prevalent|普遍存在的", "w>ing|+ing; w>pv|相关形式"),
    F("prep", "w|prevail; over|prevail over|战胜……; in|prevail in|在……中盛行", "w>over|竞争中胜出; w>in|变得普遍"),
], [(0, "senses", 0), (1, "senses", 1), (2, "forms", 1), (3, "forms", 2), (4, "prep", 2), (5, "prep", 1)], emblem="flag",
    d=[("prevailing", "流行的；占优势的"), ("prevalent", "普遍存在的")])

W("v000126", [
    P(),
    A("spread", "spread", title="prevail in 在……中盛行", seed="一种做法", team="变得普遍"),
], [(0, "senses", 0), (1, "spread", 0)], emblem="flag", intro=("spread", 0))

W("v000127", [
    T("fam", "cognition", "认知", [("cognitive", "认知的"), ("cognitively", "认知层面地")]),
    R("rel", "cognitive", "认知的", related=[("perception", "知觉"), ("reasoning", "推理")]),
    O("brain", [
        m("brain", "brain", (0, 0, 0), "cognitive ability 认知能力", "识别信息、记忆并判断。", s=1.2),
    ], [b(None), b("brain", "pulse", "识别 → 记忆 → 判断")]),
], [(0, "brain", 0), (1, "fam", 1), (2, "fam", 2), (3, "rel", 0), (4, "brain", 1), (5, "brain", 1)], emblem="brain",
    d=[("cognition", "认知"), ("cognitively", "认知层面地")])

W("v000128", [
    M("parts", "Confucian", [("Confuc-", "root", "Confucius 孔子"), ("-ian", "suffix", "相关；身份")],
      [("Confucius", "孔子的西文名字"), ("Confucian", "Confuc- + ian：儒家的", "ian"), ("Confucianism", "儒家思想", "ism")]),
    O("study", [
        m("scroll", "scroll", (0, 0.8, 0), "Confucian values", "儒家价值观。", s=1.2),
        m("table", "table", (0, 0, 0), "", "书案。", s=0.7),
        m("book", "book", (1.4, 0, 0.6), "经典", "儒家经典。", s=0.6),
    ], [b(None), b("scroll", "pulse", "Confucian values 儒家价值观")]),
], [(0, "study", 0), (1, "parts", 1), (2, "study", 1), (3, "parts", 2)], emblem="scroll",
    d=[("Confucianism", "儒家思想")])

W("v000129", [
    P(),
    O("scholar", [
        m("p", "person", (-0.6, 0, 0), "Confucian scholar", "儒家学者。", s=1.1, color="#5a3d1e"),
        m("scroll", "scroll", (0.8, 0.8, 0), "儒家典籍", "研读儒家思想。"),
    ], [b(None), b("p", "pulse", "Confucian scholar 儒家学者")]),
], [(0, "senses", 0), (1, "scholar", 1)], emblem="scroll", intro=("scholar", 0))

W("v000130", [
    O("fable", [
        m("book", "book", (0, 0, 1), "Aesop's fables", "带寓意的短故事。"),
        m("crow", "bird", (-1, 1.4, -0.6), "乌鸦", "叼着奶酪的乌鸦。"),
        m("cheese", "cheese", (-1, 0, -0.6), "奶酪", "故事里的奶酪。", s=0.5),
        m("fox", "fox", (1.2, 0, -0.4), "狐狸", "说好话骗奶酪的狐狸。"),
    ], [b(None), b("fox", "tilt", "乌鸦、狐狸和最后一句寓意")]),
    R("rel", "fable", "寓言", related=[("fabulist", "寓言作者"), ("parable", "譬喻故事")]),
], [(0, "fable", 0), (1, "rel", 0), (3, "fable", 1), (4, "fable", 0)], emblem="book")

W("v000131", [
    O("tale", [
        m("fairy", "fairy", (0, 0.4, 0), "fairy 仙女；小精灵", "带翅膀的小精灵。"),
        m("book", "book", (1.4, 0, 0.8), "fairy tale 童话故事", "童话故事不一定出现仙女。", s=0.8),
    ], [b(None), b("fairy", "orbit", "fairy tale 童话故事")]),
    R("rel", "fairy", "仙女；精灵", related=[("sprite", "精灵"), ("folktale", "民间传说")]),
], [(0, "tale", 0), (1, "tale", 1), (3, "rel", 0), (4, "tale", 1)], emblem="fairy")

W("v000132", [
    O("care", [
        m("vase", "vase", (-1, 0, 0), "delicate 易碎的", "精巧物品怕损坏。"),
        m("scope", "telescope", (1.2, 0, 0), "delicate equipment", "精密易损设备。", s=0.8),
    ], [b(None), b("vase", "tilt", "需要小心对待")]),
    F("forms", "w|delicate|脆弱的；微妙的; ly|delicately|细致或慎重地; cy|delicacy|精巧；微妙；美食", "w>ly|+ly; w>cy|+cy"),
    P(),
], [(0, "care", 0), (1, "care", 1), (2, "forms", 2), (3, "senses", 1), (4, "care", 1)], emblem="vase",
    d=[("delicately", "细致或慎重地"), ("delicacy", "精巧；微妙；美食")])

W("v000133", [
    P(),
    A("issue", "fragile", title="delicate issue 敏感问题", item="措辞要谨慎", warn="handle with care"),
], [(0, "senses", 0), (1, "issue", 0)], emblem="vase", intro=("issue", 0))

W("v000134", [
    O("court", [
        m("lawyer", "person", (-1, 0, 0), "defense attorney 辩护律师", "依法代表当事人。", s=1.1, color="#1d3557"),
        m("scales", "justice", (1.2, 0, -0.4), "法律", "美式语境：律师。"),
        m("doc", "document", (0.2, 0.9, 0.8), "power of attorney", "授权书：获授权代理人。", s=0.6),
    ], [b(None), b("lawyer", "pulse", "代表当事人处理事务"), b("doc", "pop", "power of attorney 授权书")]),
], [(0, "court", 0), (1, "court", 1), (2, "court", 2), (3, "court", 1), (4, "court", 1)], emblem="justice")

W("v000135", [
    A("deal", "deal", title="broker 经纪人；中间商", a="买方", b="卖方", mid="broker 撮合"),
    P(),
    R("rel", "broker", "经纪人", related=[("brokerage", "经纪业务"), ("mediator", "调解人")]),
], [(0, "deal", 0), (1, "deal", 0), (2, "senses", 1), (3, "rel", 0), (4, "deal", 1), (5, "deal", 1)], emblem="document",
    d=[("brokerage", "经纪业务；经纪公司")])

W("v000136", [
    P(),
    A("deal", "deal", title="broker a deal 促成交易", a="甲方", b="乙方", mid="斡旋促成"),
], [(0, "senses", 0), (1, "deal", 1)], emblem="document", intro=("deal", 0))

W("v000137", [
    O("campus", [
        m("hall", "building", (0, 0, -1), "大学学院", "dean of the faculty：学院院长。"),
        m("dean", "person", (0, 0, 1), "dean 院长", "负责某个学院的高阶管理者。", s=1.2, color="#5a189a"),
    ], [b(None), b("dean", "pulse", "dean 院长")]),
    F("ph", "w|dean|院长; fac|dean of the faculty|学院院长; stu|dean of students|学生事务主管", "w>fac|学院; w>stu|学生事务"),
    R("rel", "dean", "院长", contrast=[("principal", "中小学校长")]),
], [(0, "campus", 0), (1, "campus", 1), (2, "ph", 2), (3, "rel", 0), (4, "ph", 1)], emblem="building")

W("v000138", [
    A("rank", "ladder", title="deputy 副职；代理人", top="director 主任", items="deputy 副职（可代行职责）;assistant 助手"),
    F("rel", "w|deputy|副职；代理人; ize|deputize|授权代理; as|assistant|助手（不一定有代理权）", "w>ize|+ize; w>as|对比"),
    P(),
], [(0, "rank", 0), (1, "rank", 0), (2, "senses", 1), (3, "rel", 2), (4, "rank", 0)], emblem="person",
    d=[("deputize", "授权代理")])

W("v000139", [
    P(),
    A("rank", "ladder", title="deputy manager 副经理", top="manager 经理", items="deputy manager 副经理"),
], [(0, "senses", 0), (1, "rank", 0)], emblem="person", intro=("rank", 0))

W("v000140", [
    A("cause", "cause", title="hence 因此", cause="前面的原因", effect="后面的结果", word="hence"),
    F("rel", "h|hence|因此；从现在起; th|therefore|因此; thus|thus|因此；以这种方式; yr|two years hence|从现在起两年后",
      "h>th|同类连接语; h>thus|同类连接语; h>yr|正式用法"),
], [(0, "cause", 0), (1, "cause", 1), (2, "rel", 3), (3, "rel", 2), (4, "cause", 1)], emblem="chart")

W("v000141", [
    M("parts", "equitable", [("equit-", "root", "equity 公平"), ("-able", "suffix", "形容词")],
      [("equity", "equity 公平；权益"), ("equitable", "equit + able：公平的", "able")]),
    A("fair", "fair", title="equitable 公正合理 ≠ equal 数量相同", equal="equal 平均分", fair="equitable 按需分"),
], [(0, "fair", 1), (1, "parts", 1), (2, "fair", 0), (3, "fair", 1), (4, "fair", 1)], emblem="justice",
    d=[("equity", "公平；权益")])

W("v000142", [
    O("tea", [
        m("kettle", "kettle", (-1, 0, 0), "electric kettle 电热水壶", "烧水用的壶。"),
        m("pot", "teapot", (1.2, 0, 0.2), "teapot 茶壶", "泡茶用的壶。"),
    ], [b(None), b("kettle", "boil", "先烧水"), b("pot", "pulse", "再倒进茶壶")]),
    F("rel", "w|kettle|水壶; el|electric kettle|电热水壶; ful|kettleful|一壶的量; tp|teapot|茶壶（泡茶）", "w>el|种类; w>ful|+ful 量; w>tp|对比"),
], [(0, "tea", 0), (1, "tea", 2), (2, "rel", 3), (3, "tea", 1), (4, "rel", 1)], emblem="kettle")

W("v000143", [
    O("pot", [
        m("pot", "cookpot", (0, 0, 0), "lid 盖子", "遮在容器开口上的盖。", s=1.2),
    ], [b(None), b("pot", "open", "把盖掀开一点")]),
    R("rel", "lid", "盖子", related=[("cap", "小瓶盖；帽子"), ("cover", "覆盖物")]),
], [(0, "pot", 0), (1, "pot", 0), (2, "rel", 0), (3, "pot", 1), (4, "pot", 0)], emblem="cookpot")

W("v000144", [
    T("fam", "memor-", "记忆", [("memory", "记忆"), ("memorial", "纪念的"), ("memorandum", "备忘录")]),
    F("clip", "w|memorandum|正式备忘录; memo|memo|常用简称; mou|memorandum of understanding|谅解备忘录", "w>memo|缩略; w>mou|搭配"),
    O("meeting", [
        m("table", "table", (0, 0, 0), "会议", "会议结束后书面记下达成的事项。"),
        m("doc", "document", (0, 0.85, 0), "memorandum 备忘录", "以后能回看的书面记录。", s=0.8),
        m("a", "person", (-1.6, 0, 0), "", "与会者。", s=0.8),
        m("b", "person", (1.6, 0, 0), "", "与会者。", s=0.8, color="#2a9d8f"),
    ], [b(None), b("doc", "pop", "书面记下，以后回看")]),
], [(0, "meeting", 0), (1, "fam", 3), (2, "clip", 1), (3, "meeting", 1), (4, "clip", 2)], emblem="document")

W("v000145", [
    O("desk", [
        m("mug", "mug", (0, 0, 0), "coffee mug 马克杯", "通常带把手的杯子。", s=1.3),
    ], [b(None), b("mug", "spin", "桌上的杯子")]),
    P(),
    F("rel", "w|mug|马克杯；抢劫; ing|mugging|街头抢劫; cup|coffee cup|咖啡杯", "w>ing|动词义; w>cup|相关"),
], [(0, "desk", 0), (1, "desk", 1), (2, "senses", 1), (3, "rel", 2), (4, "senses", 2), (5, "desk", 1)], emblem="mug",
    d=[("mugging", "街头抢劫")])

W("v000146", [
    P(),
    O("street", [
        m("victim", "person", (0.8, 0, 0), "被抢的人", "mug someone：在街头抢劫某人。"),
        m("mugger", "person", (-1.8, 0, 0.4), "抢劫者", "街头抢劫：新闻中的事件。", color="#212529"),
    ], [b(None), b("mugger", "slide", "mug someone 抢劫某人")]),
], [(0, "senses", 0), (1, "street", 1)], emblem="mug", intro=("street", 0))

W("v000147", [
    O("room", [
        m("sofa", "sofa", (0, 0, -1), "沙发", "地板只在沙发前铺了一块毯子。"),
        m("rug", "rug", (0, 0, 0.6), "wool rug 小地毯", "一块可搬动的地毯。"),
    ], [b(None), b("rug", "pulse", "rug：一块可搬动的地毯")], ground="#c9a97a"),
    R("rel", "rug", "小地毯", contrast=[("carpet", "铺满地面的地毯")], related=[("mat", "垫子"), ("area rug", "区域地毯")]),
], [(0, "room", 0), (1, "room", 1), (2, "rel", 0), (3, "rel", 0), (4, "room", 1), (5, "room", 1)], emblem="rug")

W("v000148", [
    P(),
    O("bar", [
        m("stool", "stool", (-0.6, 0, 0), "bar stool 吧台凳", "常无靠背的凳子。"),
        m("foot", "stool", (1, 0, 0.4), "footstool 脚凳", "放脚的矮凳。", s=0.5),
    ], [b(None), b("stool", "spin", "bar stool 吧台凳")]),
    R("rel", "stool", "凳子；粪便", related=[("footstool", "脚凳"), ("sample", "样本")]),
], [(0, "bar", 0), (1, "senses", 1), (2, "rel", 0), (3, "bar", 1), (4, "bar", 1)], emblem="stool")

W("v000149", [
    P(),
    O("lab", [
        m("tube", "testtube", (0, 0, 0), "stool sample", "医学语境：粪便样本。", s=1.3),
    ], [b(None), b("tube", "pulse", "stool sample 粪便样本")]),
], [(0, "senses", 0), (1, "lab", 1)], emblem="testtube", intro=("lab", 0))

W("v000150", [
    O("sky", [
        m("p", "person", (-1.2, 0, 0.6), "naked eye 肉眼", "不借助器具，直接用双眼看。"),
        m("scope", "telescope", (1.2, 0, 0), "望远镜", "naked eye 指不用望远镜、显微镜。"),
        m("moon", "sun", (0, 3.4, -3), "月亮", "肉眼就能看到的天体。", s=0.6),
    ], [b(None), b("p", "tilt", "直接用双眼观察")], sky="#1d2b3a", ground="#2b3a4a"),
    F("forms", "w|naked|裸体的；无遮盖的; n|nakedness|赤裸; eye|naked eye|肉眼", "w>n|+ness; w>eye|不借助器具"),
], [(0, "sky", 0), (1, "sky", 1), (2, "forms", 2), (3, "sky", 1), (4, "forms", 2)], emblem="telescope",
    d=[("nakedness", "赤裸")])
