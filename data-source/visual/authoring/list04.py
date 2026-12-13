from visual_dsl import *  # noqa: F401,F403

W("v000151", [
    O("cradle", [
        m("baby", "baby", (0, 0, 0), "infant 婴儿", "婴儿；幼儿。", s=1.2),
    ], [b(None), b("baby", "swing", "infancy 婴儿期")]),
    F("age", "inf|infant|婴儿; nb|newborn|新生儿; tod|toddler|刚学走路的幼儿; cy|infancy|婴儿期；起步阶段",
      "inf>nb|更细的称呼; inf>tod|更细的称呼; inf>cy|名词：时期"),
], [(0, "cradle", 0), (1, "cradle", 1), (2, "age", 2), (3, "age", 3), (4, "cradle", 1)], emblem="baby",
    d=[("infancy", "婴儿期")])

W("v000152", [
    T("tree", "ancestor", "祖先", [("ancestry", "血统；祖先谱系"), ("ancestral", "祖先的"), ("descendant", "后代（方向相反）")]),
    F("line", "a|ancestor|祖先（往上）; me|我|; d|descendant|后代（往下）", "a>me|代代相传; me>d|代代相传"),
], [(0, "tree", 0), (1, "tree", 2), (2, "tree", 3), (3, "line", 2), (4, "tree", 3)], emblem="tree",
    d=[("ancestry", "血统；祖先谱系"), ("ancestral", "祖先的")])

W("v000153", [
    O("put", [
        m("candle", "candle", (-0.8, 0, 0), "熄灭的蜡烛", "把燃烧的蜡烛罩住，火苗没了。"),
        m("ext", "extinguisher", (1.2, 0, 0.2), "extinguisher 灭火器", "灭火器或熄灭装置。"),
    ], [b(None), b("candle", "snuff", "火苗没了，只剩一点烟"), b("ext", "spray", "extinguish a fire 扑灭火灾")]),
    F("fam", "w|extinguish|扑灭；熄灭; er|extinguisher|灭火器; ed|extinguished|已经熄灭的", "w>er|+er 工具; w>ed|+ed"),
], [(0, "put", 2), (1, "fam", 2), (2, "put", 1), (3, "put", 2)], emblem="candle",
    d=[("extinguisher", "灭火器；熄灭装置"), ("extinguished", "已经熄灭的")])

W("v000154", [
    H("sound", [("heir", "/eər/", "继承人：h 不发音"), ("air", "/eər/", "空气")], True, "heir 的 h 不读，与 air 同音。"),
    F("fam", "w|heir|继承人; ess|heiress|女继承人; in|inherit|继承", "w>ess|+ess 女性; w>in|动作"),
    O("legacy", [
        m("chest", "chest", (1, 0, 0), "家族遗产", "被指定接手的家族遗产。"),
        m("heir", "person", (-1, 0, 0), "heir 继承人", "heir 是接受者。", s=1.1, color="#5a189a"),
    ], [b(None), b("chest", "open", "heir to …… 的继承人")]),
], [(0, "legacy", 0), (1, "sound", 0), (2, "fam", 2), (3, "legacy", 1), (4, "legacy", 1)], emblem="chest",
    d=[("heiress", "女继承人")])

W("v000155", [
    O("fog", [
        m("sea", "sea", (0, 0, 0), "", "海面。"),
        m("boat", "ship", (0, 0, -0.8), "远处的小船", "被雾吞没，再看已没有踪影。", s=0.7),
        m("fog", "fog", (0, 0, -0.8), "雾", "vanish：突然或完全不见。"),
    ], [b(None), b("boat", "fade", "vanish without a trace 消失得无影无踪")], sky="#cfd8dc"),
    F("rel", "w|vanish|消失；突然不见; pt|vanishing point|消失点; dis|disappear|一般的消失", "w>pt|合成; w>dis|近义"),
], [(0, "fog", 0), (1, "rel", 2), (2, "fog", 1), (3, "fog", 1)], emblem="ship")

W("v000156", [
    O("look", [
        m("scout", "person", (-0.6, 0, 0), "scout 侦察员", "先去观察寻找的人。", color="#6a994e"),
        m("scope", "telescope", (0.8, 0, 0.2), "观察", "先去查看情况。", s=0.7),
    ], [b(None), b("scout", "twist", "先去观察寻找")]),
    P(),
    F("fam", "w|scout|侦察；物色; ing|scouting|侦察；童军活动; out|scout out|勘察找到; tal|talent scout|星探", "w>ing|+ing; w>out|短语; w>tal|搭配"),
], [(0, "look", 0), (1, "look", 1), (2, "senses", 1), (3, "fam", 2), (4, "fam", 3)], emblem="telescope",
    d=[("scouting", "侦察；童军活动")])

W("v000157", [
    P(),
    O("talent", [
        m("scout", "person", (-1, 0, 0.6), "scout for talent", "物色人才。", color="#6a994e"),
        m("stage", "stage", (0.6, 0, -0.6), "舞台", "台上的表演者。"),
        m("star", "person", (0.6, 0, -0.6), "人才", "被物色到的人才。", color="#ffb703"),
    ], [b(None), b("star", "pulse", "scout for talent 物色人才")]),
], [(0, "senses", 0), (1, "talent", 1)], emblem="telescope", intro=("talent", 0))

W("v000158", [
    O("bored", [
        m("face", "face", (0, 0, 0), "boredom 无聊", "无聊、厌倦的状态。", mood="bored"),
    ], [b(None), b("face", "tilt", "out of boredom 因为无聊")]),
    M("parts", "boredom", [("bore", "root", "使人厌烦"), ("-dom", "suffix", "状态名词")],
      [("bore", "bore 使人厌烦"), ("boredom", "bore + dom：无聊的状态", "dom")]),
    F("adj", "w|bore|使厌烦; ed|bored|感到无聊的（人）; ing|boring|令人无聊的（事）", "w>ed|-ed 感受; w>ing|-ing 原因"),
], [(0, "bored", 0), (1, "parts", 1), (2, "adj", 2), (3, "bored", 1)], emblem="face")

W("v000159", [
    O("zoo", [
        m("lion", "lion", (0.8, 0, 0), "tame animal 驯养动物", "野性受控制，变得温顺。"),
        m("tamer", "person", (-1.2, 0, 0.4), "tamer 驯兽者", "驯服的过程。", color="#d62828"),
    ], [b(None), b("lion", "pulse", "野性受控制"), b("tamer", "swing", "驯服的过程")]),
    P(),
    F("fam", "w|tame|驯服的；驯服; un|untamed|未驯服的; er|tamer|驯兽者", "w>un|un- 否定; w>er|+r 人"),
    A("curb", "curb", title="tame inflation 控制通货膨胀", line="物价", flat="被控制住"),
], [(0, "zoo", 0), (1, "zoo", 1), (2, "senses", 1), (3, "fam", 2), (4, "curb", 0), (5, "zoo", 1)], emblem="lion",
    d=[("untamed", "未驯服的"), ("tamer", "驯兽者")])

W("v000160", [
    P(),
    A("curb", "curb", title="tame inflation 控制通货膨胀", line="通胀率", flat="被控制住"),
], [(0, "senses", 0), (1, "curb", 1)], emblem="lion", intro=("curb", 0))

W("v000161", [
    F("fam", "n|tedium|无聊乏味; adj|tedious|冗长乏味的", "n>adj|形容词"),
    A("check", "tedium", title="tedious task 繁琐任务", rows="一遍遍核对表格", clock="时间被拉得很长"),
    R("rel", "tedious", "冗长乏味的", related=[("repetitive", "重复的"), ("monotonous", "单调的")]),
], [(0, "check", 0), (1, "fam", 1), (2, "rel", 0), (3, "check", 1), (4, "check", 1)], emblem="document",
    d=[("tedium", "无聊乏味")])

W("v000162", [
    F("fam", "w|supreme|最高的; cy|supremacy|至高地位; sup|superior|较优越的（不必最高）", "w>cy|名词; w>sup|对比"),
    A("court", "ladder", title="supreme 最上层", top="Supreme Court 最高法院", items="上诉法院;地方法院"),
], [(0, "court", 0), (1, "fam", 1), (2, "fam", 2), (3, "court", 0), (4, "court", 0)], emblem="justice",
    d=[("supremacy", "至高地位")])

W("v000163", [
    O("heart", [
        m("heart", "heart", (0, 0, 0), "coronary artery 冠状动脉", "像冠一样环绕心脏的血管。", s=1.3),
    ], [b(None), b("heart", "pulse", "corona 冠：环绕心脏")]),
    F("ph", "w|coronary|冠状动脉的; art|coronary artery|冠状动脉; hd|coronary heart disease|冠心病; n|a coronary|心脏病发作（非正式）",
      "w>art|搭配; w>hd|疾病; w>n|名词用法"),
], [(0, "heart", 0), (1, "heart", 1), (2, "ph", 2), (3, "ph", 3)], emblem="heart")

W("v000164", [
    P(),
    O("heart", [
        m("heart", "heart", (0, 0, 0), "suffer a coronary", "突发心脏病。", s=1.3, alarm=True),
    ], [b(None), b("heart", "shake", "suffer a coronary 突发心脏病")]),
], [(0, "senses", 0), (1, "senses", 1), (2, "heart", 1)], emblem="heart", intro=("heart", 0))

W("v000165", [
    T("fam", "decide", "决定", [("decision", "决定；决心"), ("decisive", "决定性的；果断的")]),
    P(senses=[("decisive goal", "决定性的", "决定结果"), ("decisive action", "果断的", "处事果断")], active=1),
    O("goal", [
        m("pitch", "field", (0, 0, 0), "关键一球", "关键一球改变比赛结果。", s=0.7),
        m("ball", "ball", (-1, 0, 0), "decisive goal", "决定性的一球。"),
        m("boss", "person", (0, 0, 1.8), "立即做决定", "decisive action：果断行动。", color="#1d3557"),
    ], [b(None), b("ball", "slide", "关键一球 · 立即决定")], ground="#6aa84f"),
], [(0, "senses", 0), (1, "fam", 2), (2, "senses", 0), (3, "goal", 1), (4, "goal", 1)], emblem="field")

W("v000166", [
    O("two", [
        m("volcano", "volcano", (-1.4, 0, -0.4), "volcanic ash 火山灰", "粉末状的灰。"),
        m("tree", "tree", (1.8, 0, 0), "ash tree 白蜡树", "同形的另一个词：活树。"),
    ], [b(None), b("volcano", "erupt", "一个偏粉末"), b("tree", "pulse", "一个是活树")]),
    F("ph", "w|ash|灰；白蜡树; es|ashes|灰烬；骨灰; wood|ash wood|白蜡木", "w>es|复数; w>wood|木材"),
], [(0, "two", 1), (1, "two", 0), (2, "ph", 2), (3, "two", 2), (4, "two", 1)], emblem="volcano")

W("v000167", [
    P(),
    O("tree", [
        m("tree", "tree", (0, 0, 0), "ash tree 白蜡树", "一种树：白蜡树。", s=1.3),
    ], [b(None), b("tree", "pulse", "ash tree 白蜡树")], ground="#8fb36b"),
], [(0, "senses", 0), (1, "tree", 1)], emblem="tree", intro=("tree", 0))

W("v000168", [
    O("clean", [
        m("mop", "mop", (0, 0, 0), "floor mop 拖把", "先拿起工具。"),
        m("bucket", "bucket", (1.2, 0, 0.4), "水桶", "拖地的水桶。"),
    ], [b(None), b("mop", "mop", "再动手拖地")]),
    P(),
    F("ph", "w|mop|拖把；拖地; up|mop up|擦干；收拾残局; ing|mopping|清洁动作", "w>up|短语; w>ing|+ping"),
], [(0, "clean", 0), (1, "senses", 1), (2, "ph", 2), (3, "clean", 1), (4, "clean", 0)], emblem="mop",
    d=[("mopping", "清洁动作")])

W("v000169", [
    P(),
    O("clean", [
        m("mop", "mop", (0, 0, 0), "mop the floor", "拖地。"),
        m("p", "person", (-1, 0, 0), "", "正在拖地的人。"),
    ], [b(None), b("mop", "mop", "mop the floor 拖地")], ground="#d8c3a5"),
], [(0, "senses", 0), (1, "clean", 1)], emblem="mop", intro=("clean", 0))

W("v000170", [
    A("small", "trivial", title="petty 盯着不值一提的小事", thing="小事", big="被放大"),
    F("rel", "w|petty|琐碎的；小气的; ness|pettiness|小气；琐碎; tri|trivial|不重要的; cash|petty cash|零用现金", "w>ness|+ness; w>tri|相关; w>cash|中性搭配"),
], [(0, "small", 0), (1, "small", 1), (2, "rel", 2), (3, "rel", 3), (4, "small", 1)], emblem="chart",
    d=[("pettiness", "小气；琐碎")])

W("v000171", [
    A("small", "trivial", title="a mere trifle 区区小事", thing="trifle", big="只是件小事"),
    P(),
    F("rel", "w|trifle|小事; ing|trifling|微不足道的; tri|trivial|不重要的", "w>ing|+ing; w>tri|接近"),
], [(0, "small", 0), (1, "senses", 1), (2, "rel", 2), (3, "small", 1), (4, "small", 0)], emblem="chart",
    d=[("trifling", "微不足道的")])

W("v000172", [
    P(),
    A("small", "trivial", title="trifle with 轻视；玩弄……", thing="别人的感情", big="不认真对待"),
], [(0, "senses", 0), (1, "small", 1)], emblem="chart", intro=("small", 0))

W("v000173", [
    A("empty", "vacuum", title="vacuum 真空：缺少物质的空间", inside="vacuum", outside="空气"),
    O("clean", [
        m("vac", "vacuumcleaner", (0, 0, 0), "vacuum cleaner 吸尘器", "利用压差吸尘。"),
        m("rug", "rug", (0, 0, 0.8), "", "地毯。", s=0.8),
    ], [b(None), b("vac", "suck", "口语：vacuum = 用吸尘器清扫")]),
    F("ph", "w|vacuum|真空; cl|vacuum cleaner|吸尘器; pk|vacuum-packed|真空包装的; in|in a vacuum|在真空中；脱离实际", "w>cl|工具; w>pk|包装; w>in|短语"),
    P(),
], [(0, "empty", 0), (1, "empty", 1), (2, "clean", 1), (3, "ph", 2), (4, "senses", 2), (5, "ph", 3)], emblem="vacuumcleaner")

W("v000174", [
    P(),
    O("clean", [
        m("vac", "vacuumcleaner", (0, 0, 0), "vacuum cleaner 吸尘器", "真空吸尘器。", s=1.3),
    ], [b(None), b("vac", "suck", "vacuum cleaner 吸尘器")]),
], [(0, "senses", 0), (1, "clean", 1)], emblem="vacuumcleaner", intro=("clean", 0))

W("v000175", [
    P(),
    O("carpet", [
        m("vac", "vacuumcleaner", (0, 0, -0.2), "vacuum the carpet", "用吸尘器清理地毯。"),
        m("rug", "rug", (0, 0, 0.4), "地毯", "被清理的地毯。"),
        m("p", "person", (-1.4, 0, -0.2), "", "正在吸尘的人。", s=0.9),
    ], [b(None), b("vac", "suck", "vacuum the carpet 用吸尘器清理地毯")]),
], [(0, "senses", 0), (1, "carpet", 1)], emblem="vacuumcleaner", intro=("carpet", 0))

W("v000176", [
    O("basin", [
        m("basin", "basin", (-1, 0, 0), "soak in water", "毛巾放入水盆，慢慢浸湿。"),
        m("tub", "bathtub", (1.4, 0, 0), "泡澡", "人坐进浴缸：一次浸泡。", s=0.8),
    ], [b(None), b("basin", "soak", "液体长时间接触、渗进去"), b("tub", "pulse", "have a soak 泡澡")]),
    F("forms", "w|soak|浸泡; ed|soaked|湿透的; ing|soaking|浸泡；很湿的", "w>ed|+ed; w>ing|+ing"),
], [(0, "basin", 1), (1, "basin", 1), (2, "forms", 2), (3, "basin", 2), (4, "basin", 1)], emblem="basin",
    d=[("soaked", "湿透的"), ("soaking", "浸泡；很湿的")])

W("v000177", [
    P(),
    O("bath", [
        m("tub", "bathtub", (0, 0, 0), "have a soak 泡澡", "在浴缸里泡一会儿。", s=1.2),
    ], [b(None), b("tub", "pulse", "have a soak 泡澡")]),
], [(0, "senses", 0), (1, "bath", 1)], emblem="bathtub", intro=("bath", 0))

W("v000178", [
    O("chew", [
        m("face", "face", (0, 0, 0), "chew 咀嚼", "用牙齿把食物嚼碎。", mood="chew"),
    ], [b(None), b("face", "pulse", "反复咀嚼 · chew over 反复思考")]),
    F("ph", "w|chew|咀嚼; gum|chewing gum|口香糖; y|chewy|有嚼劲的; over|chew over|反复思考", "w>gum|合成; w>y|+y; w>over|比喻"),
], [(0, "chew", 0), (1, "chew", 0), (2, "ph", 2), (3, "chew", 1), (4, "chew", 0)], emblem="face")

W("v000179", [
    O("wood", [
        m("axe", "axe", (0, 0, 0), "axe 斧头", "砍东西的斧头（美式 ax）。"),
        m("logs", "logs", (1.4, 0, 0.3), "木头", "chop with an axe 用斧头砍。", s=0.8),
    ], [b(None), b("axe", "chop", "chop with an axe")]),
    P(),
    A("cut", "cut", title="axe a project 砍掉项目", items="项目 A;项目 B;项目 C", hit="项目 B"),
    R("rel", "axe", "斧头", related=[("axeman", "持斧者"), ("chop", "砍切动作")]),
], [(0, "wood", 0), (1, "wood", 1), (2, "senses", 1), (3, "rel", 0), (4, "cut", 0), (5, "wood", 1)], emblem="axe")

W("v000180", [
    P(),
    A("cut", "cut", title="axe a project 取消项目", items="新项目;培训计划;年度预算", hit="新项目"),
], [(0, "senses", 0), (1, "cut", 0)], emblem="axe", intro=("cut", 0))

W("v000181", [
    O("cellar", [
        m("barrel", "barrel", (-0.8, 0, 0), "barrel 大木桶", "圆筒形容器。"),
        m("oil", "oildrum", (1, 0, 0.2), "a barrel of oil", "石油计量单位：一桶。"),
    ], [b(None), b("barrel", "pulse", "圆筒容器"), b("oil", "pulse", "石油计量单位")]),
    P(),
    R("rel", "barrel", "桶", related=[("barrel-shaped", "桶形的"), ("cask", "类似的桶")]),
], [(0, "cellar", 1), (1, "cellar", 2), (2, "senses", 1), (3, "rel", 0), (4, "senses", 1), (5, "cellar", 2)], emblem="barrel")

W("v000182", [
    P(),
    O("hill", [
        m("car", "car", (-2, 0.6, 0), "barrel down", "以很大势头高速冲下。", r=0),
        m("road", "road", (0, 0, 0), "下坡路", "一路冲下去。"),
    ], [b(None), b("car", "slide", "barrel down 高速冲下……")]),
], [(0, "senses", 0), (1, "hill", 1)], emblem="barrel", intro=("hill", 0))

W("v000183", [
    O("blades", [
        m("knife", "knife", (-1.6, 0, 0), "刀刃", "薄而突出的形状。"),
        m("fan", "fan", (0.2, 0, -0.4), "fan blade 风扇叶片", "机器叶片。"),
        m("grass", "grass", (1.8, 0, 0.4), "a blade of grass", "一片草叶。"),
    ], [b(None), b("fan", "spin", "薄而突出：刀刃 · 叶片 · 草叶")], ground="#8fb36b"),
    F("ph", "w|blade|刀刃；叶片; raz|razor blade|刀片; fan|fan blade|风扇叶片", "w>raz|刀片; w>fan|叶片"),
], [(0, "blades", 0), (1, "blades", 1), (2, "ph", 2), (3, "blades", 1), (4, "blades", 0)], emblem="fan")

W("v000184", [
    O("bolt", [
        m("bolt", "bolt", (0, 0, 0), "bolt 螺栓", "nuts and bolts 螺母和螺栓。", s=1.3),
    ], [b(None), b("bolt", "tighten", "tighten a bolt 拧紧螺栓")]),
    P(),
    O("sit", [
        m("p", "person", (0, 0, 0), "sit bolt upright", "坐得笔直。", s=1.2),
    ], [b(None), b("p", "stretch", "bolt upright 笔直地")]),
], [(0, "bolt", 1), (1, "bolt", 1), (2, "senses", 1), (3, "sit", 1)], emblem="bolt")

W("v000185", [
    P(),
    O("run", [
        m("door", "door", (-1.5, 0, -0.6), "从这里", "bolt from：从……突然逃走。"),
        m("p", "person", (-1.5, 0, 0.2), "突然冲出", "像弹出去一样猛冲。"),
    ], [b(None), b("p", "jump", "bolt from 从……突然逃走")], act=True),
], [(0, "senses", 0), (1, "run", 1)], emblem="bolt", intro=("run", 0))

W("v000186", [
    O("glue", [
        m("bottle", "gluebottle", (-1, 0, 0), "glue 胶水", "瓶装胶水：名词。"),
        m("planks", "planks", (1, 0, 0), "粘在一起", "动词：用胶粘在一起。", s=0.6),
    ], [b(None), b("bottle", "tilt", "名词：胶 · 动词：粘")]),
    P(),
    F("ph", "w|glue|胶水；粘合; ed|glued|粘住的; scr|glued to the screen|目不转睛; adh|adhesive|粘合剂", "w>ed|+d; ed>scr|比喻; w>adh|近义"),
], [(0, "glue", 0), (1, "senses", 1), (2, "ph", 3), (3, "glue", 1), (4, "glue", 1)], emblem="gluebottle",
    d=[("glued", "粘住的")])

W("v000187", [
    P(),
    O("join", [
        m("bottle", "gluebottle", (-1.2, 0, 0), "胶水", "涂上胶水。"),
        m("planks", "planks", (0.8, 0, 0), "glue together", "粘在一起。", s=0.7),
    ], [b(None), b("planks", "squash", "glue together 粘在一起")]),
], [(0, "senses", 0), (1, "join", 1)], emblem="gluebottle", intro=("join", 0))

W("v000188", [
    O("cafe", [
        m("grinder", "coffeegrinder", (0, 0, 0), "grind coffee beans", "压着反复磨。", s=1.2),
    ], [b(None), b("grinder", "grind", "压着反复磨")]),
    F("forms", "w|grind|磨碎; past|ground|过去式/过去分词; er|grinder|研磨机; ing|grinding|研磨", "w>past|不规则; w>er|+er; w>ing|+ing"),
    A("daily", "tedium", title="daily grind 日复一日的辛苦", rows="每天重复的繁重工作", clock="日复一日"),
    P(),
], [(0, "cafe", 0), (1, "forms", 1), (2, "forms", 3), (3, "daily", 0), (4, "senses", 2), (5, "cafe", 1)], emblem="coffeegrinder",
    d=[("ground", "过去式和过去分词"), ("grinder", "研磨机"), ("grinding", "研磨")])

W("v000189", [
    P(),
    O("rub", [
        m("a", "millstone", (0, 0, 0), "grind against", "两面相互摩擦。"),
    ], [b(None), b("a", "grind", "grind against 与……摩擦")]),
], [(0, "senses", 0), (1, "rub", 1)], emblem="millstone", intro=("rub", 0))

W("v000190", [
    P(),
    A("daily", "tedium", title="daily grind 日常苦差事", rows="单调繁重的工作", clock="日复一日"),
], [(0, "senses", 0), (1, "daily", 0)], emblem="coffeegrinder", intro=("daily", 0))

W("v000191", [
    O("horse", [
        m("horse", "horse", (0, 0, 0), "挽具 harness", "使拉力受控的挽具。", harness=True),
    ], [b(None), b("horse", "pulse", "使拉力受控")], ground="#a7c47a"),
    P(),
    R("rel", "harness", "挽具；利用", related=[("safety harness", "安全带"), ("utilize", "利用")]),
    O("wind", [
        m("turbine", "windturbine", (0, 0, 0), "harness energy", "控制并利用风的力量。"),
    ], [b(None), b("turbine", "spin", "牵引 → 利用能源")]),
], [(0, "horse", 0), (1, "horse", 1), (2, "senses", 1), (3, "rel", 0), (4, "wind", 1), (5, "horse", 1)], emblem="windturbine")

W("v000192", [
    P(),
    O("wind", [
        m("turbine", "windturbine", (-1, 0, 0), "harness energy", "利用风能发电。"),
        m("t2", "windturbine", (1.4, 0, -1), "", "风力发电机。", s=0.8),
    ], [b(None), b(None, "spin", "harness energy 利用能源")], ground="#9cbf6b"),
], [(0, "senses", 0), (1, "wind", 1)], emblem="windturbine", intro=("wind", 0))

W("v000193", [
    O("dig", [
        m("spade", "spade", (0, 0, 0), "spade 铁锹", "挖土或翻土用的铲。"),
        m("soil", "sandpile", (1.2, 0, 0.3), "泥土", "dig with a spade 用铁锹挖。", s=0.8, color="#7a5c3e"),
    ], [b(None), b("spade", "dig", "挖土 · 翻土")]),
    R("rel", "spade", "铁锹", contrast=[("shovel", "搬运散料的铲")], related=[("spadeful", "一铲的量"), ("spades", "黑桃")]),
], [(0, "dig", 0), (1, "dig", 1), (2, "rel", 0), (3, "rel", 0), (4, "dig", 1)], emblem="spade")

W("v000194", [
    O("mould", [
        m("bread", "bread", (0, 0, 0), "mould growth 霉菌生长", "面包上长出霉斑。", s=1.4, mouldy=True),
    ], [b(None), b("bread", "pulse", "mouldy 发霉的")]),
    H("spell", [("mould", "/məʊld/", "英式拼写"), ("mold", "/moʊld/", "美式拼写")], True, "英式 mould，美式 mold。"),
    P(),
    F("fam", "w|mould|霉；模具；塑造; y|mouldy|发霉的; ing|moulding|成型；装饰线条", "w>y|+y; w>ing|+ing"),
], [(0, "mould", 1), (1, "spell", 0), (2, "senses", 1), (3, "senses", 2), (4, "fam", 2), (5, "mould", 1)], emblem="bread",
    d=[("mouldy", "发霉的"), ("moulding", "成型；装饰线条")])

W("v000195", [
    P(),
    O("cast", [
        m("tray", "mouldtray", (0, 0, 0), "pour into a mould", "倒入模具。", s=1.2),
    ], [b(None), b("tray", "pour", "pour into a mould 倒入模具")]),
], [(0, "senses", 0), (1, "cast", 1)], emblem="mouldtray", intro=("cast", 0))

W("v000196", [
    P(),
    O("shape", [
        m("clay", "dough", (0, 0.2, 0), "mould into shape", "塑造成形。", s=1.4, color="#c08552"),
        m("hands", "hands", (0, -0.4, 0), "双手", "像模具一样赋形。", s=0.8),
    ], [b(None), b("clay", "stretch", "mould into shape 塑造成形")]),
], [(0, "senses", 0), (1, "shape", 1)], emblem="mouldtray", intro=("shape", 0))

W("v000197", [
    P(),
    A("make", "cause", title="render + 宾语 + 形容词", cause="render it", effect="useless 无用", word="使成为"),
    O("help", [
        m("a", "person", (-0.8, 0, 0), "render assistance", "提供帮助。", color="#2a9d8f"),
        m("b", "person", (0.8, 0, 0), "", "得到帮助的人。", color="#6c757d"),
    ], [b(None), b("a", "approach", "render assistance 提供帮助")]),
    A("pc", "render", title="rendering 渲染", wire="线框", shade="渲染后"),
], [(0, "senses", 0), (1, "make", 1), (2, "help", 1), (3, "pc", 1), (4, "senses", 2)], emblem="computer",
    d=[("rendering", "渲染")])

W("v000198", [
    P(),
    O("help", [
        m("a", "person", (-0.8, 0, 0), "render assistance", "提供帮助。", color="#2a9d8f"),
        m("b", "person", (0.8, 0, 0), "", "需要帮助的人。", color="#6c757d"),
    ], [b(None), b("a", "approach", "render assistance 提供帮助")]),
], [(0, "senses", 0), (1, "help", 1)], emblem="person", intro=("help", 0))

W("v000199", [
    P(),
    O("pc", [
        m("pc", "computer", (0, 0, 0), "render an image", "把模型渲染成图像。", s=1.2),
    ], [b(None), b("pc", "render", "render an image 渲染图像")]),
], [(0, "senses", 0), (1, "pc", 1)], emblem="computer", intro=("pc", 0))

W("v000200", [
    O("wall", [
        m("wall", "wall", (0, 0, 0), "loophole 狭窄孔口", "城墙上供射箭的狭窄孔口。"),
    ], [b(None), b("wall", "pulse", "loupe + hole：狭孔")]),
    M("parts", "loophole", [("loop", "root", "loupe 狭孔"), ("hole", "root", "孔")],
      [("loupe", "中古英语 loupe：狭孔"), ("loophole", "loupe + hole", "hole")]),
    A("gap", "loophole", title="规则中的漏洞", rule="规则", slip="钻漏洞"),
    F("ph", "w|loophole|漏洞; ex|exploit a loophole|钻漏洞; cl|close a loophole|堵住漏洞", "w>ex|利用; w>cl|堵住"),
], [(0, "wall", 0), (1, "parts", 1), (2, "gap", 0), (3, "ph", 2)], emblem="wall")
