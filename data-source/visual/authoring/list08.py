from visual_dsl import *  # noqa: F401,F403

W("v000351", [
    O("hall", [
        m("stage", "stage", (0, 0, -0.8), "symphony orchestra", "交响乐团。"),
        m("cond", "person", (0, 0, 1.4), "conductor 指挥", "带领整个乐团。", r=3.14, color="#111111"),
        m("s1", "person", (-1.6, 0, -0.6), "弦乐", "musician 乐手。", s=0.7, color="#6d4c41"),
        m("s2", "person", (-0.5, 0, -1), "木管", "乐手。", s=0.7, color="#2a9d8f"),
        m("s3", "person", (0.6, 0, -1), "铜管", "乐手。", s=0.7, color="#e9c46a"),
        m("s4", "person", (1.6, 0, -0.6), "打击乐", "乐手。", s=0.7, color="#e76f51"),
    ], [b(None), b("cond", "swing", "弦乐 · 木管 · 铜管 · 打击乐 共同演奏")]),
    F("fam", "w|orchestra|管弦乐队; al|orchestral|管弦乐的; sym|symphony orchestra|交响乐团; c|conductor|指挥", "w>al|+al; w>sym|搭配; w>c|相关"),
], [(0, "hall", 0), (1, "fam", 3), (2, "hall", 1)], emblem="stage",
    d=[("orchestral", "管弦乐的")])

W("v000352", [
    O("play", [
        m("tp", "trumpet", (0, 1.2, 0), "trumpet 小号", "按下活塞，吹响金属小号。", s=1.4),
    ], [b(None), b("tp", "play", "play the trumpet 吹小号")]),
    F("fam", "w|trumpet|小号; er|trumpeter|小号演奏者; pl|play the trumpet|吹小号", "w>er|+er 人; w>pl|乐器前用 the"),
], [(0, "play", 0), (1, "fam", 2), (2, "play", 1)], emblem="trumpet",
    d=[("trumpeter", "小号演奏者")])

W("v000353", [
    O("church", [
        m("lectern", "lectern", (0, 0, -0.4), "讲台", "教堂里布道。"),
        m("pr", "person", (0, 0, -1), "preacher 布道者", "preach a sermon 讲道。", color="#212529"),
    ], [b(None), b("pr", "pulse", "preach a sermon 讲道")]),
    F("fam", "w|preach|布道；宣扬; er|preacher|布道者; ser|preach a sermon|讲道; pr|practise what you preach|言行一致", "w>er|+er; w>ser|搭配; w>pr|习语"),
    P(),
], [(0, "church", 0), (1, "senses", 1), (2, "fam", 1), (3, "fam", 3), (4, "church", 1)], emblem="lectern",
    d=[("preacher", "布道者")])

W("v000354", [
    P(),
    O("lecture", [
        m("a", "person", (-0.8, 0, 0), "preach about", "日常劝说：宣扬……", color="#9d0208"),
        m("b", "person", (0.8, 0, 0), "", "听人说教。", r=3.14, s=0.9),
    ], [b(None), b("a", "bounce", "preach about 宣扬……")]),
], [(0, "senses", 0), (1, "lecture", 1)], emblem="lectern", intro=("lecture", 0))

W("v000355", [
    O("page", [
        m("book", "book", (0, 0, 0), "prose 散文", "按句子和段落展开的文字。", s=1.5),
    ], [b(None), b("book", "pulse", "write in prose 用散文写作")]),
    F("cmp", "p|prose|散文（句子 · 段落）; v|verse|韵文（诗行）", "p>v|相对"),
    F("ph", "w|prose; wr|write in prose|用散文写作; st|prose style|散文风格; nov|novel|小说也用 prose", "w>wr|搭配; w>st|搭配; w>nov|形式"),
], [(0, "page", 0), (1, "cmp", 1), (2, "ph", 2), (3, "ph", 3)], emblem="book")

W("v000356", [
    A("share", "pie", title="a stake in a company 公司股份", frac="你的股份", note="利益关系"),
    O("post", [
        m("stake", "stake", (0, 0, 0), "wooden stake 木桩", "打进地里的木桩。", s=1.2),
    ], [b(None), b("stake", "drive", "wooden stake 木桩")]),
    P(),
], [(0, "share", 0), (1, "post", 1), (2, "senses", 1), (3, "share", 1)], emblem="stake")

W("v000357", [
    P(),
    O("post", [
        m("a", "stake", (-0.8, 0, 0), "wooden stake", "木桩。"),
        m("b", "stake", (0.8, 0, 0), "", "木桩。", s=0.8),
    ], [b(None), b("a", "drive", "wooden stake 木桩")]),
], [(0, "senses", 0), (1, "post", 1)], emblem="stake", intro=("post", 0))

W("v000358", [
    P(),
    A("bet", "balance", title="stake everything on 孤注一掷", left="一切", right="一次机会", verdict="全押上"),
], [(0, "senses", 0), (1, "bet", 1)], emblem="stake", intro=("bet", 0))

W("v000359", [
    O("push", [
        m("p", "person", (-0.9, 0, 0), "exert effort", "用力推动。", color="#e76f51"),
        m("box", "crates", (0.6, 0, 0), "", "被推动的重物。", s=0.9),
    ], [b(None), b("box", "slide", "exert pressure on 对……施加压力")], act=True),
    F("obj", "w|exert|施加；运用; e|effort|努力; p|pressure|压力; i|influence|影响", "w>e|宾语; w>p|宾语; w>i|宾语"),
    F("fam", "w|exert|施加; ion|exertion|用力；努力; self|exert oneself|尽力; x|exit|退出（不同词）", "w>ion|+ion; w>self|短语; w>x|区分"),
], [(0, "push", 1), (1, "obj", 3), (2, "fam", 1), (3, "fam", 2), (4, "fam", 3)], emblem="crates",
    d=[("exertion", "用力；努力")])

W("v000360", [
    F("acr", "r|radio|无线电; d|detection|探测; a|and|和; rg|ranging|测距; w|radar|雷达", "r>w|ra; d>w|d; a>w|a; rg>w|r"),
    O("dish", [
        m("radar", "radar", (0, 0, 0), "radar system 雷达系统", "发出无线电信号、接收反射。"),
        m("plane", "plane", (2.4, 2.6, -1), "被探测的物体", "反射信号回来。", s=0.4),
    ], [b(None), b("radar", "sweep", "radar screen 雷达屏幕")], sky="#14213d"),
], [(0, "dish", 0), (1, "acr", 4), (2, "dish", 1), (3, "dish", 1)], emblem="radar")

W("v000361", [
    O("label", [
        m("p", "person", (0, 0, 0), "被贴标签的人", "不公正标签阻碍求助。", color="#6c757d"),
        m("tag", "signboard", (0, 2.1, 0.2), "STIGMA", "social stigma 社会污名。", s=0.5, text="STIGMA"),
    ], [b(None), b("tag", "fall", "被贴上负面标签")]),
    F("fam", "w|stigma|污名; ize|stigmatize|贴负面标签; ion|stigmatization|污名化", "w>ize|+tize; ize>ion|+ation"),
], [(0, "label", 0), (1, "label", 1), (2, "fam", 2), (3, "label", 1)], emblem="signboard",
    d=[("stigmatize", "贴上负面标签"), ("stigmatization", "污名化")])

W("v000362", [
    O("yard", [
        m("stone", "tombstone", (0, 0, 0), "grave 坟墓", "unmarked grave 无名墓。"),
    ], [b(None), b("stone", "pulse", "unmarked grave 无名墓")], sky="#adb5bd", ground="#6b8f4e"),
    P(),
    F("fam", "w|grave|坟墓；严重的; ly|gravely|严肃地；严重地; d|grave danger|严重危险", "w>ly|+ly; w>d|搭配"),
], [(0, "yard", 0), (1, "senses", 1), (2, "fam", 2), (3, "fam", 1), (4, "senses", 1)], emblem="tombstone",
    d=[("gravely", "严肃地；严重地")])

W("v000363", [
    P(),
    A("warn", "fragile", title="grave danger 严重危险", item="事态重大", warn="DANGER"),
], [(0, "senses", 0), (1, "warn", 1)], emblem="tombstone", intro=("warn", 0))

W("v000364", [
    O("legend", [
        m("chest", "chest", (0, 0, 0), "an ancient curse", "传说中的古老诅咒。"),
        m("fog", "fog", (0, 0.4, 0), "", "笼罩宝箱的诅咒。", s=0.8),
    ], [b(None), b("chest", "shake", "a curse on 对……的诅咒")], sky="#3c3a5c", ground="#4a4e69"),
    P(),
    F("fam", "w|curse|诅咒；咒骂; ed|cursed|过去式 / 被诅咒的; at|curse at someone|冲某人咒骂", "w>ed|+d; w>at|短语"),
    O("road", [
        m("car", "car", (-1, 0, 0), "交通争执", "curse at someone 冲某人咒骂。", color="#d62828"),
        m("face", "face", (1.3, 0, 0), "", "咒骂。", s=0.7, mood="yell"),
    ], [b(None), b("face", "shake", "curse at someone 冲某人咒骂")]),
], [(0, "legend", 1), (1, "senses", 1), (2, "fam", 1), (3, "fam", 2), (4, "road", 1)], emblem="chest",
    d=[("cursed", "被诅咒的")])

W("v000365", [
    P(),
    O("road", [
        m("face", "face", (0, 0, 0), "curse at", "咒骂……", mood="yell"),
    ], [b(None), b("face", "shake", "curse at 咒骂……")]),
], [(0, "senses", 0), (1, "road", 1)], emblem="face", intro=("road", 0))

W("v000366", [
    O("late", [
        m("t", "person", (-0.8, 0, 0), "老师", "scold someone for 因……责骂某人。", color="#1d3557"),
        m("s", "person", (0.9, 0, 0), "迟到的学生", "scold a student for being late。", s=0.8, r=3.14),
        m("clock", "clock", (0, 1.6, -1.6), "迟到", "被责备的事。", s=0.6),
    ], [b(None), b("t", "shake", "scold … for being late")]),
    F("fam", "w|scold|责骂; ing|scolding|一顿责骂; for|scold someone for|for 引出被责备的事", "w>ing|名词; w>for|短语"),
], [(0, "late", 0), (1, "fam", 1), (2, "late", 1)], emblem="clock",
    d=[("scolding", "一顿责骂")])

W("v000367", [
    F("fam", "w|torture|酷刑；折磨; ed|tortured|过去式和过去分词; ous|torturous|令人折磨的", "w>ed|+d; w>ous|+ous"),
    O("night", [
        m("bed", "bunkbed", (0, 0, 0), "失眠", "be tortured by insomnia。", s=0.8),
        m("clock", "clock", (1.8, 1.2, -0.6), "3:00", "一夜睡不着。", s=0.5),
        m("face", "face", (-1.6, 0.4, 0.6), "", "被失眠折磨。", s=0.6, mood="cry"),
    ], [b(None), b("face", "shake", "be tortured by insomnia（引申）")], sky="#14213d", ground="#22223b"),
], [(0, "fam", 0), (1, "fam", 0), (2, "fam", 2), (3, "night", 1)], emblem="clock",
    d=[("tortured", "过去式和过去分词"), ("torturous", "令人折磨的")])

W("v000368", [
    P(),
    O("night", [
        m("face", "face", (0, 0, 0), "be tortured by", "被……折磨。", mood="cry"),
    ], [b(None), b("face", "shake", "be tortured by 被……折磨")]),
], [(0, "senses", 0), (1, "night", 1)], emblem="face", intro=("night", 0))

W("v000369", [
    T("fam", "giant", "巨人；巨型事物", [("gigantic", "巨大的；庞大的")]),
    O("city", [
        m("big", "building", (0, 0, -1.4), "gigantic structure", "压过周围楼房的庞大建筑。", s=2.4),
        m("a", "building", (-2.4, 0, 0.4), "", "普通楼房。", s=0.6),
        m("b", "building", (2.4, 0, 0.4), "", "普通楼房。", s=0.6),
    ], [b(None), b("big", "rise", "比 big 强得多")]),
], [(0, "city", 0), (1, "fam", 1), (2, "fam", 1), (3, "city", 1)], emblem="building")

W("v000370", [
    M("parts", "fruitful", [("fruit", "root", "果实"), ("-ful", "suffix", "充满……的")],
      [("fruit", "fruit 果实"), ("fruitful", "fruit + ful：充满果实 → 富有成果的", "ful"), ("fruitless", "fruit + less：没有成果的", "less")]),
    O("tree", [
        m("tree", "tree", (0, 0, 0), "fruitful 结出果实", "讨论结出可执行方案。", fruit=True),
        m("doc", "document", (1.6, 0.3, 0.6), "可执行方案", "fruitful discussion 有成效的讨论。", s=0.6),
    ], [b(None), b("doc", "pop", "fruitful discussion 有成效的讨论")]),
], [(0, "tree", 0), (1, "parts", 1), (2, "parts", 2), (3, "tree", 1), (4, "tree", 1)], emblem="tree",
    d=[("fruitless", "没有成果的")])

W("v000371", [
    O("desk", [
        m("pile", "paperstack", (0, 0, 0), "a heap of documents", "文件越堆越高。"),
    ], [b(None), b("pile", "grow", "a heap of 一堆……")]),
    A("praise", "repeat", title="heap praise on 大加赞赏", message="好！ 太棒了！ 了不起！"),
    P(),
], [(0, "desk", 1), (1, "senses", 1), (2, "praise", 0), (3, "desk", 1)], emblem="paperstack")

W("v000372", [
    P(),
    A("praise", "repeat", title="heap praise on 大加赞扬", message="一波接一波的赞扬"),
], [(0, "senses", 0), (1, "praise", 0)], emblem="paperstack", intro=("praise", 0))

W("v000373", [
    O("shot", [
        m("car", "car", (0, 0, 0), "a blur of", "相机里移动的汽车拖成一片。", color="#e63946", blur=True),
    ], [b(None), b("car", "slide", "a blur of 模糊的一片")]),
    F("fam", "w|blur|模糊；使模糊; ed|blurred|双写 r; ing|blurring|双写 r; y|blurry|模糊的", "w>ed|+red; w>ing|+ring; w>y|+ry"),
    A("line", "calendar", title="blur the distinction 模糊区别", a="工作", b="生活"),
    P(),
], [(0, "shot", 0), (1, "senses", 1), (2, "fam", 3), (3, "line", 1), (4, "shot", 1)], emblem="car",
    d=[("blurred", "模糊的"), ("blurry", "模糊的")])

W("v000374", [
    P(),
    A("line", "calendar", title="blur the distinction 模糊区别", a="A", b="B"),
], [(0, "senses", 0), (1, "line", 1)], emblem="car", intro=("line", 0))

W("v000375", [
    O("room", [
        m("lamp", "lamp", (0, 0, 0), "dim light 昏暗的光线", "调光动作前后。", dim=True),
        m("knob", "dimmer", (1.4, 0.8, 0), "dimmer 调光器", "调暗灯光。"),
    ], [b(None), b("knob", "turn", "dim the lights 调暗灯光")], sky="#2b2d42"),
    P(),
    F("fam", "w|dim|昏暗的；调暗; ed|dimmed|双写 m; ing|dimming|双写 m; er|dimmer|调光器", "w>ed|+med; w>ing|+ming; w>er|+mer"),
], [(0, "room", 0), (1, "senses", 1), (2, "fam", 3), (3, "room", 1), (4, "room", 1)], emblem="lamp",
    d=[("dimmed", "变暗的"), ("dimmer", "调光器")])

W("v000376", [
    P(),
    O("room", [
        m("lamp", "lamp", (0, 0, 0), "dim the lights", "调暗灯光。", dim=True),
    ], [b(None), b("lamp", "dimdown", "dim the lights 调暗灯光")], sky="#2b2d42"),
], [(0, "senses", 0), (1, "room", 1)], emblem="lamp", intro=("room", 0))

W("v000377", [
    O("say", [
        m("face", "face", (0, 0, 0), "utter a word", "说出一个字。", mood="smile"),
    ], [b(None), b("face", "pulse", "utter a word 说一个字")]),
    P(),
    F("pos", "v|utter + 宾语|动词：说出; a|utter + 名词|形容词：完全的; ly|utterly|完全地", "v>a|句法位置区分; a>ly|+ly"),
], [(0, "say", 0), (1, "say", 1), (2, "senses", 1), (3, "pos", 2), (4, "pos", 1)], emblem="face",
    d=[("utterly", "完全地")])

W("v000378", [
    P(),
    A("fail", "curb", title="utter failure 彻底失败", line="计划", flat="彻底失败"),
], [(0, "senses", 0), (1, "fail", 0)], emblem="face", intro=("fail", 0))

W("v000379", [
    O("two", [
        m("face", "face", (-1.2, 0, 0), "harsh criticism 严厉批评", "语言画面。", mood="angry"),
        m("lamp", "lamp", (1.4, 0, 0), "harsh light 刺眼的光", "感官画面。", harsh=True),
    ], [b(None), b("face", "shake", "语言：严厉"), b("lamp", "pulse", "感官：刺眼 / 刺耳")]),
    F("fam", "w|harsh|严厉的；刺眼的; ly|harshly|严厉地; ness|harshness|严厉；刺耳程度", "w>ly|+ly; w>ness|+ness"),
    P(),
], [(0, "two", 1), (1, "two", 0), (2, "fam", 2), (3, "senses", 1)], emblem="lamp",
    d=[("harshly", "严厉地"), ("harshness", "严厉；刺耳程度")])

W("v000380", [
    P(),
    O("light", [
        m("lamp", "lamp", (0, 0, 0), "harsh light", "刺眼的光。", harsh=True, s=1.2),
        m("face", "face", (1.4, 0, 0.6), "", "被晃得眯眼。", s=0.6, mood="frown"),
    ], [b(None), b("lamp", "pulse", "harsh light 刺眼的光")]),
], [(0, "senses", 0), (1, "light", 1)], emblem="lamp", intro=("light", 0))

W("v000381", [
    O("lab", [
        m("proto", "generator", (0, 0, 0), "原型机", "经历挫折后成功运转。"),
        m("cup", "trophy", (1.6, 0, 0.6), "triumph 胜利", "巨大成功。", s=0.8),
        m("p", "person", (-1.6, 0, 0.6), "triumphant", "获胜的、得意的。", s=0.9),
    ], [b(None), b("p", "jump", "a triumph over adversity")]),
    F("fam", "w|triumph|胜利；获胜; ant|triumphant|获胜的；得意的; ov|triumph over …|over 接被战胜的困难", "w>ant|+ant; w>ov|短语"),
], [(0, "lab", 0), (1, "lab", 0), (2, "fam", 1), (3, "fam", 2), (4, "lab", 1)], emblem="trophy",
    d=[("triumphant", "获胜的；得意的")])

W("v000382", [
    P(),
    A("climb", "ladder", title="triumph over 战胜……", items="困难;挫折;失败", top="胜利"),
], [(0, "senses", 0), (1, "climb", 0)], emblem="trophy", intro=("climb", 0))

W("v000383", [
    O("rain", [
        m("face", "face", (0, 0, 0), "feel miserable", "感觉很痛苦。", mood="cry"),
        m("cloud", "cloud", (0, 2.6, 0), "", "糟糕的心情。", s=0.6, storm=True),
    ], [b(None), b("face", "shake", "feel miserable 描述感受")], sky="#6c757d"),
    F("fam", "w|miserable|痛苦的；少得可怜的; y|misery|痛苦; ly|miserably|悲惨地", "w>y|名词; w>ly|副词"),
    P(),
], [(0, "rain", 0), (1, "senses", 1), (2, "fam", 2), (3, "senses", 1), (4, "rain", 1)], emblem="face",
    d=[("misery", "痛苦"), ("miserably", "悲惨地")])

W("v000384", [
    P(),
    A("few", "shortfall", title="miserable amount 少得可怜的数量", have="得到", need="应有"),
], [(0, "senses", 0), (1, "few", 0)], emblem="face", intro=("few", 0))

W("v000385", [
    O("store", [
        m("rack", "rack", (0, 0, 0), "storage rack 储物架", "放东西的架子。"),
    ], [b(None), b("rack", "pulse", "storage rack · clothes rack")]),
    P(),
    O("brain", [
        m("brain", "brain", (0, 1, 0), "rack one's brains", "绞尽脑汁。"),
    ], [b(None), b("brain", "squash", "rack one's brains 绞尽脑汁")]),
], [(0, "store", 0), (1, "store", 1), (2, "senses", 1), (3, "brain", 1)], emblem="rack")

W("v000386", [
    P(),
    O("guilt", [
        m("face", "face", (0, 0, 0), "be racked with guilt", "被内疚折磨。", mood="frown"),
    ], [b(None), b("face", "shake", "be racked with 饱受……折磨")]),
], [(0, "senses", 0), (1, "guilt", 1)], emblem="rack", intro=("guilt", 0))

W("v000387", [
    O("stage", [
        m("stage", "stage", (0, 0, -0.6), "戏剧", "文学或戏剧中的悲剧。"),
        m("masks", "masks", (0, 1.4, 0), "tragedy · comedy", "悲剧与喜剧相对。"),
    ], [b(None), b("masks", "spin", "tragedy ↔ comedy")]),
    F("fam", "w|tragedy|悲剧；惨剧; ic|tragic|悲惨的; ly|tragically|悲惨地; c|comedy|喜剧（相对）", "w>ic|形容词; ic>ly|+ally; w>c|相对"),
    A("life", "curb", title="personal tragedy 个人悲剧", line="生活", flat="惨剧"),
], [(0, "life", 0), (1, "stage", 1), (2, "fam", 3), (3, "life", 0)], emblem="masks",
    d=[("tragic", "悲惨的"), ("tragically", "悲惨地")])
