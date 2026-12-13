from visual_dsl import *  # noqa: F401,F403

W("v000001", [
    O("run", [
        m("runner", "person", (-2, 0, 1.2), "逆风奔跑", "strive：顶着阻力一步步向目标努力。"),
        m("road", "path", (0.9, 0, -0.2), "通往终点的路", "路很长，但每一步都在靠近。", r=1.2),
        m("goal", "flag", (2.4, 0, -1.4), "目标 goal", "strive for a goal：为目标奋斗。"),
        m("wind", "wind", (1, 1.2, 0), "逆风", "迎面的风代表困难，奋斗就是不停下脚步。"),
    ], [b(None), b("runner", "walk", "一步步靠近终点")], act=True),
    F("use", "w|strive|努力；奋斗; to|strive to do|努力做某事; for|strive for|为目标奋斗; ing|striving|努力的过程",
      "w>to|接不定式; w>for|接目标; w>ing|名词化"),
], [(0, "run", 0), (1, "use", 2), (2, "use", 3), (3, "run", 1)], emblem="flag", d=[("striving", "努力的过程")])

W("v000002", [
    O("scale", [
        m("pallet", "crates", (0, 0.35, 0), "整托盘货物", "一托盘货物刚好一公吨。"),
        m("scale", "weighscale", (0, 0, 0), "1000 kg", "过磅读数 1000 千克 = 1 tonne。", reading="1000 kg"),
    ], [b(None), b("scale", "pulse", "1 tonne = 1000 kg")]),
    F("unit", "t|tonne|公吨 1000 kg; kg|kilogram|千克; mt|metric ton|公吨; ton|ton|不同制度不一定等量",
      "t>kg|= 1000 ×; t>mt|同义; t>ton|注意区分"),
], [(0, "scale", 0), (1, "scale", 1), (3, "unit", 3), (4, "unit", 2), (5, "scale", 1), (6, "scale", 1)], emblem="weighscale")

W("v000003", [
    P("senses", senses=[("peculiar", "奇怪的", "怪异"), ("peculiar to", "为……所特有", "独有")], active=0),
    O("only", [
        m("island", "bayshore", (0, 0, 0), "只在这里", "peculiar to：只在这个地方才有。"),
        m("plant", "flower", (0, 0, 0), "特有的花", "这种花为这座岛所特有。", s=1.3, color="#b5179e"),
    ], [b(None), b("plant", "pulse", "peculiar to = 只在这里才有")]),
    F("forms", "w|peculiar|奇怪的；独特的; n|peculiarity|奇特之处; adv|peculiarly|特别地",
      "w>n|+ity 名词; w>adv|+ly 副词"),
], [(0, "senses", 0), (1, "senses", 1), (2, "forms", 2), (3, "only", 1), (4, "only", 1)], emblem="flower",
    d=[("peculiarity", "奇特之处"), ("peculiarly", "特别地")])

W("v000004", [
    O("farm", [
        m("barn", "barn", (-1.4, 0, -1), "farm 农场", "名词：经营农业的地方。"),
        m("sign", "signboard", (1.6, 0, 0.8), "FARM", "农场招牌 = 地点（名词）。", text="FARM"),
        m("cow", "cow", (1.2, 0, -1.2), "dairy farm 奶牛场", "养奶牛的农场。", s=0.8),
        m("field", "furrows", (0, 0, 1.6), "田地", "田里的耕种活动就是动词 farm。", s=0.8),
    ], [b(None), b("sign", "pulse", "地点：farm 农场"), b("field", None, "动作：耕种、养殖"), b("cow", None, "dairy farm 奶牛场")], ground="#8fb36b"),
    T("family", "farm", "农场 / 耕种", [("farmer", "农民", "+er 人"), ("farming", "农业经营", "+ing")]),
], [(0, "farm", 0), (1, "farm", 1), (2, "farm", 2), (3, "family", 2), (4, "farm", 2), (5, "farm", 3)], emblem="barn",
    d=[("farmer", "农民"), ("farming", "农业经营")])

W("v000005", [
    P(),
    O("till", [
        m("farmer", "person", (-1.2, 0, 0.8), "农民", "farm the land：在土地上耕种。", color="#7a5c2e"),
        m("field", "furrows", (0.6, 0, 0), "土地 land", "播种、养殖都属于 farm 的动作。"),
    ], [b(None), b("farmer", "sow", "farm the land 耕种土地")], ground="#8fb36b", act=True),
], [(0, "senses", 0), (1, "till", 1)], emblem="furrows", intro=("till", 0))

W("v000006", [
    O("bay", [
        m("bay", "bayshore", (0, 0, 0), "bay 海湾", "海岸向内弯进的水域。"),
        m("boat", "ship", (0, 0, 0.4), "港湾里的船", "harbor 港湾：可以停船的海湾。", s=0.5),
    ], [b(None), b("bay", "pulse", "海岸向内弯进的水域"), b("boat", "sail", "harbor 港湾")], sky="#9fd3f2"),
    P(),
    O("dock", [
        m("shed", "warehouse", (0, 0, -0.6), "loading bay 装卸区", "建筑里专供装卸的一块空间。"),
        m("truck", "truck", (0, 0, 1.6), "卡车", "卡车倒进装卸平台 loading dock。"),
    ], [b(None), b("truck", "retreat", "loading dock 装卸平台")]),
], [(0, "bay", 1), (1, "senses", 0), (2, "senses", 2), (3, "dock", 1), (4, "bay", 2)], emblem="bayshore")

W("v000007", [
    P(),
    O("dock", [
        m("shed", "warehouse", (0, 0, -0.6), "loading bay 装卸区", "仓库里专门停车装卸货物的隔间。"),
        m("truck", "truck", (0, 0, 1.6), "卡车", "卡车倒进 loading bay 卸货。"),
        m("boxes", "crates", (1.8, 0, 0.2), "货物", "在装卸区搬上搬下的货物。", s=0.7),
    ], [b(None), b("truck", "retreat", "loading bay 装卸区")]),
], [(0, "senses", 0), (1, "dock", 1)], emblem="warehouse", intro=("dock", 0))

W("v000008", [
    O("map", [
        m("gulf", "bayshore", (0, 0, 0), "gulf 海湾", "海岸之间开阔的水面，比 bay 更大。", s=1.3, wide=True),
    ], [b(None), b("gulf", "pulse", "Persian Gulf 波斯湾")], sky="#9fd3f2"),
    A("gap", "gap", title="a gulf between 两方之间的鸿沟", left="一方观点", right="另一方观点", mid="gulf 鸿沟"),
    R("rel", "gulf", "海湾；鸿沟", related=[("gap", "差距"), ("chasm", "深沟；巨大分歧")]),
    P(),
], [(0, "map", 0), (1, "gap", 0), (2, "rel", 0), (3, "senses", 2), (4, "map", 1)], emblem="bayshore")

W("v000009", [
    P(),
    A("gap", "gap", title="a gulf between 之间的巨大差距", left="富人", right="穷人", mid="巨大差距"),
], [(0, "senses", 0), (1, "gap", 0)], emblem="bayshore", intro=("gap", 0))

W("v000010", [
    O("spray", [
        m("can", "spraybottle", (0, 0, 0), "insect spray 杀虫喷雾", "喷瓶里装的是喷剂（名词）。"),
    ], [b(None), b("can", "spray", "液体散成细小水滴")]),
    P(),
    F("fam", "w|spray|喷雾；喷洒; er|sprayer|喷雾器; mist|mist|细雾",
      "w>er|+er 工具; w>mist|相关词"),
], [(0, "spray", 0), (1, "spray", 1), (2, "senses", 1), (3, "fam", 2), (4, "spray", 1), (5, "spray", 1)], emblem="spraybottle",
    d=[("sprayer", "喷雾器")])

W("v000011", [
    P(),
    O("garden", [
        m("can", "spraybottle", (-0.9, 0, 0.4), "喷洒", "spray with：用……喷洒。"),
        m("plant", "pot", (0.9, 0, 0), "植物", "用水喷洒植物叶子。"),
    ], [b(None), b("can", "spray", "spray the plants with water")]),
], [(0, "senses", 0), (1, "garden", 1)], emblem="spraybottle", intro=("garden", 0))

W("v000012", [
    O("dive", [
        m("sea", "sea", (0, 1.5, 0), "水面", "submerge：没入水面之下。", clear=True),
        m("sub", "submarine", (0, 1.8, 0.4), "潜水艇", "潜水艇下潜，整个没入水中。"),
    ], [b(None), b("sub", "sink", "潜入水中")], sky="#9fd3f2"),
    M("parts", "submerge", [("sub-", "prefix", "在下"), ("merge", "root", "mergere 浸入")],
      [("submerge", "sub-（在下）+ mergere（浸入）"), ("submerged", "没入水中的", "ed"), ("submersion", "浸没", "sion")]),
], [(0, "dive", 0), (1, "parts", 0), (2, "parts", 1), (3, "dive", 1)], emblem="submarine",
    d=[("submerged", "没入水中的"), ("submersion", "浸没")])

W("v000013", [
    O("fish", [
        m("rod", "rod", (-1.2, 0, 0), "鱼钩上的饵", "bait：把鱼引过来的东西。"),
        m("fish", "fish", (1.2, 0.4, 0.4), "鱼", "鱼被饵吸引游过来。"),
        m("pond", "pond", (0.6, 0, 0.2), "水塘", "垂钓的水面。", s=1.2),
    ], [b(None), b("fish", "approach", "用东西把目标引过来")]),
    P(),
    R("rel", "bait", "诱饵", related=[("lure", "引诱"), ("decoy", "诱饵；诱骗物")]),
], [(0, "fish", 0), (1, "fish", 1), (2, "senses", 1), (3, "rel", 0), (4, "fish", 1), (5, "fish", 1)], emblem="rod")

W("v000014", [
    P(),
    O("hook", [
        m("rod", "rod", (0, 0, 0), "bait a hook", "把饵装到鱼钩上。"),
        m("angler", "person", (-1.6, 0, 0.6), "钓鱼的人", "给鱼钩装饵后再抛竿。"),
    ], [b(None), b("rod", "bounce", "bait a hook 给鱼钩装饵")]),
], [(0, "senses", 0), (1, "hook", 1)], emblem="rod", intro=("hook", 0))

W("v000015", [
    O("egg", [
        m("egg", "egg", (0, 0, 0), "egg shell 蛋壳", "硬壳包在外面：最直观的 shell。"),
        m("clam", "seashell", (1.4, 0, 0.6), "贝壳", "shellfish：贝类等带壳的水产。"),
    ], [b(None), b("egg", "pulse", "硬壳包在外面"), b("clam", None, "shellfish 贝类")]),
    P(),
    O("pea", [
        m("pod", "peapod", (0, 0, 0), "去壳 shell", "宾语是豌豆时，shell 就是剥壳。"),
    ], [b(None), b("pod", "open", "shell peas 剥豌豆")]),
], [(0, "egg", 1), (1, "egg", 1), (2, "senses", 1), (3, "pea", 1), (4, "egg", 2), (5, "egg", 1)], emblem="egg",
    d=[("shelled", "去壳的"), ("shellfish", "贝类等水产")])

W("v000016", [
    P(),
    O("art", [
        m("gun", "cannon", (0, 0, 0), "artillery shell 炮弹", "火炮发射的弹体也叫 shell。"),
    ], [b(None), b("gun", "fire", "artillery shell 炮弹")]),
], [(0, "senses", 0), (1, "art", 1)], emblem="cannon", intro=("art", 0))

W("v000017", [
    P(),
    O("pea", [
        m("pod", "peapod", (0, 0, 0), "shell peas", "剥开豆荚取出豌豆。"),
        m("bowl", "bowl", (1.4, 0, 0.4), "碗", "剥好的豌豆放进碗里。", fill="#7cb342"),
    ], [b(None), b("pod", "open", "shell peas 剥豌豆")]),
], [(0, "senses", 0), (1, "pea", 1)], emblem="peapod", intro=("pea", 0))

W("v000018", [
    O("copy", [
        m("parent", "person", (-1.1, 0, 0), "父母的动作", "被模仿的人。", color="#335cbe"),
        m("child", "person", (1.1, 0, 0), "孩子模仿", "imitate：照着别人的动作和说话方式做。", s=0.7, color="#e76f51"),
    ], [b(None), b(None, "swing", "孩子跟着父母做同样的动作")]),
    T("fam", "imitate", "模仿", [("imitation", "模仿；仿制品", "+ion"), ("imitator", "模仿者", "+or")]),
], [(0, "copy", 0), (1, "fam", 2), (2, "copy", 1), (3, "copy", 1)], emblem="person",
    d=[("imitation", "模仿；仿制品"), ("imitator", "模仿者")])

W("v000019", [
    O("bush", [
        m("bush", "bush", (0, 0, 0), "wild berries 野生浆果", "灌木上的小果实。"),
    ], [b(None), b("bush", "pulse", "灌木上的小果实")], ground="#8fb36b"),
    F("comp", "w|berry|浆果; blue|blueberry|蓝莓; black|blackberry|黑莓",
      "w>blue|blue + berry; w>black|black + berry"),
], [(0, "bush", 0), (1, "comp", 2), (2, "bush", 1)], emblem="bush")

W("v000020", [
    P(senses=[("cereal crop", "谷类作物", "农田"), ("breakfast cereal", "早餐麦片", "餐桌")], active=1),
    O("field", [
        m("wheat", "wheat", (-1.3, 0, 0), "cereal crop 谷类作物", "农田里的谷穗。"),
        m("bowl", "bowl", (1.3, 0, 0.4), "breakfast cereal 早餐麦片", "加牛奶的那碗麦片。", fill="#e9c46a"),
    ], [b(None), b("wheat", None, "谷类作物"), b("bowl", "pulse", "早餐麦片")]),
], [(0, "senses", 0), (1, "senses", 0), (2, "field", 0), (3, "field", 2)], emblem="bowl")

W("v000021", [
    O("kitchen", [
        m("knife", "knife", (0, 0.1, 0), "chop 切碎", "刀起刀落：动词 chop。"),
        m("board", "board", (0, 0, 0), "chopping board 砧板", "切菜用的砧板。"),
        m("plate", "plate", (1.8, 0, 0.6), "lamb chop", "盘里的一块肉排是名词 chop。"),
    ], [b(None), b("knife", "chop", "刀起刀落"), b("plate", None, "名词：一块肉排")]),
    F("forms", "w|chop|切; board|chopping board|砧板; veg|chopped vegetables|切好的蔬菜",
      "w>board|-ing 用途; w>veg|-ed 结果"),
], [(0, "kitchen", 1), (1, "kitchen", 1), (2, "kitchen", 2), (3, "forms", 2), (4, "kitchen", 2), (5, "kitchen", 1)], emblem="knife",
    d=[("chopping board", "砧板"), ("chopped vegetables", "切好的蔬菜")])

W("v000022", [
    P(),
    O("dish", [
        m("chop", "meat", (0, 0.1, 0), "lamb chop 羊排", "带骨的一块羊排。"),
        m("plate", "plate", (0, 0, 0), "盘子", "摆到盘里的成品。"),
    ], [b(None), b("chop", "pulse", "lamb chop 羊排")]),
], [(0, "senses", 0), (1, "dish", 1)], emblem="meat", intro=("dish", 0))

W("v000023", [
    O("layers", [
        m("bread", "bread", (-1.6, 0, 0.4), "bread crust 面包皮", "面包外面较硬的一层。", s=1.5, cut=True),
        m("earth", "globe", (1.4, 0, 0), "Earth's crust 地壳", "地球外面的硬壳：同样的空间关系。"),
    ], [b(None), b("bread", "pulse", "较硬的外层"), b("earth", "spin", "地壳 · 地幔 mantle")]),
    P(),
], [(0, "layers", 1), (1, "layers", 1), (2, "layers", 2), (3, "layers", 1), (4, "layers", 2), (5, "senses", 0)], emblem="bread",
    d=[("crusty", "外皮硬脆的")])

W("v000024", [
    P(),
    O("earth", [
        m("earth", "globe", (0, 0, 0), "Earth's crust 地壳", "地球最外层的硬壳。", s=1.3),
    ], [b(None), b("earth", "spin", "Earth's crust 地壳")]),
], [(0, "senses", 0), (1, "earth", 1)], emblem="globe", intro=("earth", 0))

W("v000025", [
    O("bake", [
        m("bag", "flourbag", (-1.4, 0, 0), "wheat flour 面粉", "小麦磨成的面粉。"),
        m("bowl", "bowl", (0.4, 0, 0.3), "盆", "把面粉倒进盆里加水。", fill="#f4efe1"),
        m("dough", "dough", (1.7, 0, 0.5), "dough 面团", "揉成面团。"),
    ], [b(None), b("bag", "tilt", "倒入面粉"), b("dough", "squash", "揉成面团")]),
    H("sound", [("flour", "/ˈflaʊər/", "面粉"), ("flower", "/ˈflaʊər/", "花")], True, "flour 与 flower 同音，靠拼写和语境区分。"),
    F("kinds", "w|flour|面粉; whole|wholemeal flour|全麦面粉; wheat|wheat flour|小麦面粉; dough|dough|面团",
      "w>whole|种类; w>wheat|种类; w>dough|+ 水"),
], [(0, "bake", 0), (1, "sound", 0), (2, "kinds", 3), (3, "bake", 2)], emblem="flourbag")

W("v000026", [
    O("bulb", [
        m("garlic", "garlic", (0, 0, 0), "bulb 一头蒜", "完整一头大蒜叫 bulb。"),
    ], [b(None), b("garlic", "split", "掰开一瓣：clove of garlic")]),
    F("dish", "w|garlic|大蒜; minced|minced garlic|蒜末; bread|garlic bread|蒜香面包", "w>minced|切碎; w>bread|做成"),
], [(0, "bulb", 0), (1, "bulb", 1), (2, "dish", 2), (3, "bulb", 1), (4, "bulb", 1)], emblem="garlic")

W("v000027", [
    O("grains", [
        m("wheat", "wheat", (-1.4, 0, 0), "grain 谷物", "谷粒：一颗小而有形的东西。"),
        m("sand", "sandpile", (1.2, 0, 0.4), "a grain of sand", "沙粒也是一颗 grain。"),
        m("wood", "planks", (0, 0, -1.4), "wood grain 木纹", "顺着木材可见的纹理。", s=0.7),
    ], [b(None), b("sand", "pulse", "一颗小而有形的东西"), b("wood", None, "木材的纹理")]),
    F("forms", "w|grain|谷物；颗粒; gr|granular|颗粒状的; whole|wholegrain|全谷物制的", "w>gr|形容词; w>whole|合成词"),
    P(),
], [(0, "grains", 0), (1, "grains", 1), (2, "grains", 2), (3, "forms", 2), (4, "senses", 0)], emblem="wheat",
    d=[("granular", "颗粒状的"), ("wholegrain", "全谷物制的")])

W("v000028", [
    P(),
    O("sand", [
        m("sand", "sandpile", (0, 0, 0), "a grain of sand 一粒沙", "从沙堆里取出一粒。", s=1.3),
    ], [b(None), b("sand", "pulse", "a grain of sand")]),
], [(0, "senses", 0), (1, "sand", 1)], emblem="sandpile", intro=("sand", 0))

W("v000029", [
    O("two", [
        m("lamb", "lamb", (-1.4, 0, 0), "活的羔羊", "牧场上的小羊。"),
        m("dish", "meat", (1.4, 0.1, 0.4), "roast lamb 烤羊肉", "餐桌上的羊羔肉。"),
        m("plate", "plate", (1.4, 0, 0.4), "", "盛羊肉的盘子。"),
    ], [b(None), b("lamb", "bounce", "牧场上的小羊"), b("dish", None, "餐桌上的羊羔肉")], ground="#8fb36b"),
    R("rel", "lamb", "羔羊；羊羔肉", contrast=[("mutton", "成年羊肉"), ("sheep", "羊（动物）")]),
], [(0, "two", 0), (1, "two", 2), (2, "rel", 0), (3, "two", 1), (4, "two", 2)], emblem="lamb")

W("v000030", [
    O("loaf", [
        m("bread", "bread", (0, 0, 0), "a loaf of bread", "一个成形的整条面包。"),
        m("board", "board", (0, 0, 0), "案板", "整条面包摆在案板上。", s=1.2),
    ], [b(None), b("bread", "slice", "切成一片片 slice")]),
    F("count", "w|loaf|一条面包; pl|loaves|复数; slice|slice|一片; bun|bun|小圆面包", "w>pl|f → ves; w>slice|切开; w>bun|相关"),
], [(0, "loaf", 0), (1, "count", 1), (2, "count", 3), (3, "loaf", 1), (4, "loaf", 0)], emblem="bread")

W("v000031", [
    O("pod", [
        m("pod", "peapod", (0, 0, 0), "pea pod 豌豆荚", "剥开豆荚，每一粒都是 pea。"),
    ], [b(None), b("pod", "open", "一粒 pea · 多粒 peas")]),
    F("n", "w|pea|一粒豌豆; pl|peas|多粒; pod|pea pod|豌豆荚; bean|bean|豆类", "w>pl|+s; w>pod|合成; w>bean|上位词"),
], [(0, "pod", 0), (1, "n", 2), (2, "n", 3), (3, "pod", 1), (4, "pod", 1)], emblem="peapod")

W("v000032", [
    O("table", [
        m("mill", "peppermill", (-1, 0, 0), "black pepper 黑胡椒", "餐桌上的磨胡椒器。"),
        m("bell", "bellpepper", (1.1, 0, 0.3), "bell pepper 甜椒", "市场上的彩椒，不一定辣。"),
    ], [b(None), b("mill", "twist", "peppercorn 一粒胡椒"), b("bell", "pulse", "bell pepper 甜椒")]),
    P(senses=[("black pepper", "胡椒（调味）"), ("bell pepper", "甜椒；辣椒")], active=0),
], [(0, "table", 0), (1, "senses", 0), (2, "table", 1), (3, "table", 2), (4, "table", 1)], emblem="peppermill")

W("v000033", [
    O("grill", [
        m("grill", "grill", (0, 0, 0), "grilled sausage 烤香肠", "烤架上的香肠。"),
        m("roll", "bread", (1.8, 0, 0.6), "sausage roll", "酥皮包着香肠肉馅的点心。", s=0.6, color="#e0a85a"),
    ], [b(None), b("grill", "sizzle", "grilled sausage 烤香肠"), b("roll", "pulse", "sausage roll 香肠馅酥卷")]),
], [(0, "grill", 0), (1, "grill", 1), (2, "grill", 2)], emblem="grill")

W("v000034", [
    O("bottles", [
        m("rice", "bottle", (-1.2, 0, 0), "rice vinegar 米醋", "米醋。", color="#d9a441"),
        m("apple", "bottle", (0, 0, -0.3), "apple cider vinegar", "苹果醋。", color="#c0703a"),
        m("salad", "bowl", (1.3, 0, 0.4), "沙拉的酸味", "vinaigrette：油醋汁拌沙拉。", fill="#7cb342"),
    ], [b(None), b("salad", "pulse", "米醋 · 苹果醋 · 沙拉里的酸味"), b("apple", "bounce", "rice vinegar · apple cider vinegar · vinaigrette")]),
], [(0, "bottles", 0), (1, "bottles", 1), (2, "bottles", 2)], emblem="bottle", intro=("bottles", 0))

W("v000035", [
    A("listen", "empathy", title="sympathetic 同情的；体谅的", speaker="讲述难处", listener="先听完再表达理解"),
    T("fam", "sympathy", "同情", [("sympathetic", "同情的", "形容词"), ("sympathize", "表示同情", "动词")]),
], [(0, "listen", 0), (1, "fam", 2), (2, "listen", 0), (3, "listen", 1), (4, "listen", 1)], emblem="person",
    d=[("sympathy", "同情"), ("sympathize", "表示同情")])

W("v000036", [
    O("road", [
        m("road", "road", (0, 0, 0), "expressway 高速公路", "快速直达的道路。"),
        m("car", "car", (-2, 0, 0.3), "疾驰的车", "express：快行、直达。"),
    ], [b(None), b("car", "slide", "express + way")]),
    M("parts", "expressway", [("express", "root", "快行；直达"), ("way", "root", "道路")],
      [("express", "快行、直达"), ("expressway", "express + way = 高速公路", "way")]),
    F("cmp", "w|expressway|高速公路; tr|express train|特快列车; mw|motorway|高速公路（英）", "w>tr|express 快; w>mw|同义"),
], [(0, "road", 0), (1, "parts", 1), (2, "cmp", 2), (3, "road", 1), (4, "road", 1)], emblem="car")

W("v000037", [
    M("parts", "aquaculture", [("aqua", "root", "水"), ("culture", "root", "培育")],
      [("aqua", "aqua 表示水"), ("aquaculture", "aqua + culture：在水中养殖", "culture")]),
    F("rel", "w|aquaculture|水产养殖; aq|aquatic|水生的; agri|agriculture|农业", "w>aq|aqua 水; w>agri|culture 培育"),
    O("cage", [
        m("sea", "sea", (0, 0, 0), "海湾", "在海湾里养殖。"),
        m("cage", "netcage", (0, 0, 0.4), "养鱼网箱", "网箱里人工养殖的鱼，不是捕捞的野生鱼。"),
    ], [b(None), b("cage", "pulse", "aquaculture industry 水产养殖业")], sky="#9fd3f2"),
], [(0, "parts", 0), (1, "parts", 1), (2, "rel", 2), (3, "cage", 1), (4, "cage", 1)], emblem="netcage")

W("v000038", [
    O("river", [
        m("fish", "fish", (0, 0.5, 0), "salmon 鲑鱼", "逆流游回产卵地的鲑鱼。", color="#f08a5d"),
        m("water", "pond", (0, 0, 0), "河流", "鲑鱼逆流而上。", s=1.4),
    ], [b(None), b("fish", "jump", "逆流游回产卵地")]),
    H("sound", [("salmon", "/ˈsæmən/", "鲑鱼：字母 l 不发音")], True, "常见读法不读字母 l。"),
    F("food", "w|salmon|三文鱼; fil|salmon fillet|三文鱼片; roe|salmon roe|鲑鱼卵; sm|smoked salmon|烟熏三文鱼",
      "w>fil|切片; w>roe|鱼卵; w>sm|烟熏"),
], [(0, "river", 0), (1, "sound", 0), (2, "food", 2), (3, "river", 1), (4, "food", 3)], emblem="fish")

W("v000039", [
    A("clash", "collide", title="clash 冲突；碰撞", left="观点 A", right="观点 B", hit="冲撞！"),
    R("rel", "clash", "冲突", related=[("conflict", "冲突"), ("mismatch", "不相配")]),
    P(),
], [(0, "clash", 0), (1, "clash", 1), (2, "clash", 1), (3, "rel", 0), (4, "clash", 1), (5, "senses", 0)], emblem="drum")

W("v000040", [
    P(),
    A("clash", "collide", title="clash with 冲突；不协调", left="日程 A", right="日程 B", hit="时间撞了"),
], [(0, "senses", 0), (1, "clash", 1)], emblem="drum", intro=("clash", 0))

W("v000041", [
    P(),
    O("lecture", [
        m("desk", "lectern", (0, 0, -0.8), "dull lecture", "单调乏味的讲座。"),
        m("speaker", "person", (0, 0, -1.4), "讲者", "语调平平。"),
        m("a", "person", (-1, 0, 1), "打瞌睡的听众", "听得昏昏欲睡。", s=0.8),
        m("b", "person", (1, 0, 1), "", "听众也在点头打盹。", s=0.8, color="#7a7a7a"),
    ], [b(None), b("a", "tilt", "乏味的讲座让人犯困")]),
    O("knife", [
        m("knife", "knife", (0, 0.2, 0), "dull knife 钝刀", "刀刃钝了：dull 的另一义。", dull=True),
        m("lamp", "lamp", (1.6, 0, -0.4), "暗淡的光", "dull light：光线暗淡。", dim=True),
    ], [b(None), b("knife", "pulse", "刀刃钝 · 光线暗")]),
    F("forms", "w|dull|乏味的；钝的; v|dull (v.)|使变钝; ed|dulled|过去式/过去分词; n|dullness|乏味；迟钝", "w>v|动词; v>ed|-ed; w>n|+ness"),
], [(0, "senses", 0), (1, "lecture", 1), (2, "knife", 1), (3, "forms", 2), (4, "forms", 3)], emblem="knife",
    d=[("dulled", "使变钝（过去式）"), ("dullness", "乏味；迟钝；暗淡")])

W("v000042", [
    P(),
    O("knife", [
        m("knife", "knife", (0, 0.2, 0), "dull knife 钝刀", "刀刃不锋利，切不动。", dull=True),
        m("board", "board", (0, 0, 0), "砧板", "钝刀在砧板上切不开。"),
    ], [b(None), b("knife", "chop", "dull knife 钝刀")]),
], [(0, "senses", 0), (1, "knife", 1)], emblem="knife", intro=("knife", 0))

W("v000043", [
    O("tube", [
        m("tube", "tube", (0, 0, 0), "hollow tube 空心管", "外面有形，里面是空的。"),
    ], [b(None), b("tube", "spin", "外面有形、里面缺东西")]),
    P(),
    F("rel", "w|hollow|空心的; out|hollow out|挖空; emp|emptiness|空虚（相关词）", "w>out|短语动词; w>emp|相关词"),
], [(0, "tube", 0), (1, "tube", 1), (2, "senses", 1), (3, "rel", 2), (4, "rel", 2), (5, "tube", 1)], emblem="tube")

W("v000044", [
    P(),
    O("gift", [
        m("box", "giftbox", (0, 0, 0), "hollow promise 空洞承诺", "包装漂亮，打开却是空的：没有兑现依据的承诺。"),
    ], [b(None), b("box", "open", "打开一看，里面空空")]),
], [(0, "senses", 0), (1, "gift", 1)], emblem="giftbox", intro=("gift", 0))

W("v000045", [
    O("hall", [
        m("a", "person", (-0.6, 0, -0.6), "交谈的人", "两个人在说话。", color="#335cbe"),
        m("b", "person", (0.6, 0, -0.6), "", "交谈的另一方。", color="#2a9d8f"),
        m("passer", "person", (-2.4, 0, 1.2), "路过的人", "overhear：路过时偶然听到，不是故意偷听。", color="#e76f51"),
    ], [b(None), b("passer", "walk", "偶然听到谈话")]),
    F("forms", "w|overhear|无意中听到; past|overheard|过去式/过去分词; ear|eavesdrop|故意偷听; look|overlook|over + look", "w>past|变化; w>ear|对照; w>look|同构形"),
], [(0, "hall", 0), (1, "hall", 1), (2, "forms", 1), (3, "forms", 2), (4, "forms", 3), (5, "hall", 1)], emblem="person",
    d=[("overheard", "过去式和过去分词")])

W("v000046", [
    P(),
    O("field", [
        m("pitch", "field", (0, 0, 0), "football pitch 足球场", "画好线的球场。"),
        m("ball", "ball", (0, 0.2, 0.6), "球", "pitch 也指投球。"),
    ], [b(None), b("ball", "jump", "投球 · 球场")], ground="#6aa84f"),
    F("fam", "w|pitch|抛；投; er|pitcher|投手; sp|sales pitch|销售推介; idea|pitch an idea|推介点子", "w>er|+er 人; w>sp|推介; w>idea|动词"),
    O("sell", [
        m("desk", "lectern", (0, 0, -0.6), "推介", "把点子“抛”给听众。"),
        m("seller", "person", (0, 0, -1.2), "推销员", "sales pitch：销售推介。"),
        m("idea", "bulb", (0, 2.2, -0.6), "点子", "像球一样抛出去的点子。", s=0.7),
    ], [b(None), b("idea", "approach", "把点子抛给听众")]),
], [(0, "senses", 0), (1, "senses", 2), (2, "fam", 3), (3, "sell", 1), (4, "field", 1)], emblem="field")

W("v000047", [
    P(),
    O("sell", [
        m("desk", "lectern", (0, 0, -0.6), "sales pitch 销售推介", "推销员的说辞。"),
        m("seller", "person", (0, 0, -1.2), "推销员", "向客户推介产品。"),
        m("client", "person", (0, 0, 1.4), "客户", "听推介的人。", color="#7a7a7a", r=3.14),
    ], [b(None), b("seller", "swing", "sales pitch 销售推介")]),
], [(0, "senses", 0), (1, "sell", 1)], emblem="lectern", intro=("sell", 0))

W("v000048", [
    P(),
    O("idea", [
        m("seller", "person", (-1.4, 0, 0), "推销想法", "pitch an idea：把想法“投”给对方。"),
        m("idea", "bulb", (-0.8, 1.6, 0), "想法", "灯泡代表点子。", s=0.6),
        m("boss", "person", (1.6, 0, 0), "听的人", "接住想法的人。", color="#7a7a7a"),
    ], [b(None), b("idea", "slide", "pitch an idea 推销一个想法")]),
], [(0, "senses", 0), (1, "idea", 1)], emblem="bulb", intro=("idea", 0))

W("v000049", [
    O("lion", [
        m("lion", "lion", (-1.2, 0, 0), "狮吼", "lion roars：持续响亮的吼声。"),
        m("car", "car", (1.4, 0, 0.6), "车流轰鸣", "roar of traffic。", s=0.8),
    ], [b(None), b("lion", "roar", "持续而响亮的声音"), b("car", "slide", "车流轰鸣")]),
    A("sound", "sound", title="roar 吼叫；轰鸣", source="roar", level="响度"),
    F("rel", "w|roar|吼叫；轰鸣; ing|roaring|咆哮的；轰鸣的; rum|rumble|隆隆作响", "w>ing|-ing 形容词; w>rum|相关词"),
], [(0, "lion", 1), (1, "sound", 0), (2, "lion", 2), (3, "rel", 2), (4, "sound", 0), (5, "lion", 1)], emblem="lion",
    d=[("roaring", "咆哮的；轰鸣的")])

W("v000050", [
    P(),
    O("traffic", [
        m("road", "road", (0, 0, 0), "roar of traffic", "交通轰鸣声。"),
        m("car", "car", (-2, 0, 0.3), "车", "车流发出持续轰鸣。"),
        m("truck", "truck", (1.6, 0, -0.4), "卡车", "重型车辆的轰鸣。", s=0.7),
    ], [b(None), b("car", "slide", "roar of traffic 交通轰鸣声")]),
], [(0, "senses", 0), (1, "traffic", 1)], emblem="lion", intro=("traffic", 0))
