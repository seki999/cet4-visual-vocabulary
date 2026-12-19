"""Build offline learning data from authored stories and the unchanged vocabulary."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def forms(word):
    result = {word, word + "s", word + "es", word + "d", word + "ed", word + "ing"}
    if word.endswith("y"):
        result.update({word[:-1] + "ies", word[:-1] + "ied"})
    if word.endswith("e"):
        result.add(word[:-1] + "ing")
    if word:
        result.update({word + word[-1] + "ed", word + word[-1] + "ing"})
    result.update({"weep": ["wept"], "grind": ["ground"], "sew": ["sewn"]}.get(word, []))
    return result


def pattern(word):
    return re.compile(r"\b(?:" + "|".join(re.escape(value) for value in sorted(forms(word), key=len, reverse=True)) + r")\b", re.I)


def wid(number):
    return f"v{number:06d}"


def sentence(text):
    return re.sub(r"; ([a-z])", lambda m: ". " + m[1].upper(), text)


def question(qid, part, prompt, options, answer, translation, explanation, ids,
             transcript=None, passage="", image=None, tested=None, reviewed=True):
    return dict(id=qid, part=part, prompt=prompt, transcript=transcript or [], passage=passage,
                options=options, answer=answer, translation=translation, explanation=explanation,
                wordIds=ids, testedWordIds=tested if tested is not None else ids,
                difficulty="B1", application=explanation, reviewed=reviewed,
                **({"image": image} if image else {}))


def choices(word, correct):
    pos = word["partOfSpeech"]
    bank = {"n.": "appointment", "v.": "negotiate", "adj.": "annual", "adv.": "carefully"}
    category = next((key for key in bank if key in pos), "n.")
    distractors = [value for key, value in bank.items() if key != category and value.lower() != correct.lower()]
    return [correct] + distractors[:3]


OVERRIDES = {
    "v000083": ("A single clap broke the silence after the speech.", "演讲结束后，一声拍手打破了寂静。"),
    "v000251": ("The historical record says that he was sent to gaol.", "历史记录说他曾被送进监狱。"),
    "v000340": ("The worker herded the cattle back into the enclosure.", "工人把牛群赶回了围栏。"),
}


def cloze(word):
    text, translation = OVERRIDES.get(word["id"], (word["example"]["en"], word["example"]["zh"]))
    match = pattern(word["word"]).search(text)
    if not match:
        raise ValueError(f"No target form in source sentence: {word['id']} {word['word']}: {text}")
    correct = match[0]
    prompt = text[:match.start()] + "____" + text[match.end():]
    options = choices(word, correct)
    rotation = int(word["id"][1:]) % len(options)
    options = options[rotation:] + options[:rotation]
    return question(word["id"] + "-p5", 5, prompt, options, options.index(correct),
                    translation, f"原句中的 {correct} 对应 {word['word']}（{word['partOfSpeech']}，{word['meaning']}）。结合句法位置和句意选择，其他选项的词性或语义不符合此处。",
                    [word["id"]], reviewed=word["id"] in {"v000301", "v000302", "v000303"})


PHOTO = {
    "list08": (351, "An orchestra is gathered on a stage.", ["A worker is repairing a sink.", "A group is planting trees.", "The stage is empty."]),
    "list01": (7, "Goods are being unloaded in a loading bay.", ["A boat is sinking.", "People are planting trees.", "An office is empty."]),
    "list02": (52, "The mill contains industrial equipment.", ["A child is riding a pony.", "A chef is cutting fruit.", "The room contains only beds."]),
    "list03": (149, "A doctor is discussing a stool sample with a patient.", ["A farmer is driving a truck.", "A person is playing badminton.", "A theatre audience is applauding."]),
    "list04": (184, "The technician is tightening a bolt.", ["A person is watering flowers.", "A crowd is crossing a bridge.", "A waiter is serving soup."]),
    "list05": (206, "A woman is sewing a cloth bag.", ["A man is repairing a server.", "The woman is swimming.", "People are boarding a train."]),
    "list06": (261, "A woman is tying a ribbon around a gift.", ["A crowd is in a courtroom.", "The woman is driving.", "A man is carrying a ladder."]),
    "list07": (303, "A woman is touching a sheer curtain.", ["A person is climbing a rock face.", "The window has no covering.", "A man is repairing a car."]),
}
RESPONSES = {
    "list08": (385, "Where should we put the new storage racks?", ["Beside the warehouse loading area.", "At half past nine.", "Yes, she plays the trumpet."], "新的储物架应放在哪里？", "storage racks 是储物架，where 要求地点回应，装卸区旁是适当的地点。"),
    "list01": (30, "Where should I put the fresh loaf?", ["On the table beside the bread knife.", "At three o'clock.", "Yes, I drove there."], "新鲜面包应该放在哪里？", "loaf 指一条面包，询问地点时应选择面包的放置位置。"),
    "list02": (90, "When will she receive her diploma?", ["At the ceremony tomorrow.", "Under the spare tyre.", "It is a steel factory."], "她什么时候会获得文凭？", "diploma 指毕业文凭，when 要求时间回答。"),
    "list03": (142, "Could you fill the kettle before the meeting?", ["Certainly, I will add some water.", "The train is late.", "She is our attorney."], "会议前你能给水壶加水吗？", "kettle 是水壶，适当回应是同意加水。"),
    "list04": (193, "Where is the spade for the garden work?", ["Beside the wheelbarrow.", "At half past two.", "It tastes sweet."], "园艺工作要用的铁锹在哪里？", "spade 是铁锹，where 要求地点回答。"),
    "list05": (247, "Have you confirmed our rooms at the inn?", ["Yes, the owner sent a confirmation.", "It is a type of fabric.", "The forest is very green."], "你确认过旅馆的房间了吗？", "inn 是小旅馆，回答确认预订的情况符合语境。"),
    "list06": (261, "Which ribbon should I use for the gift?", ["The red one on the counter.", "The board meets tomorrow.", "The wall needs sanding."], "礼物应该用哪条丝带？", "ribbon 指丝带，选择具体一条才能回答 which。"),
    "list07": (303, "Will these sheer curtains let daylight through?", ["Yes, the fabric is translucent.", "The cliff is far away.", "The shipment left yesterday."], "这些轻薄窗帘能透过日光吗？", "布料义 sheer 表示轻薄透明，故肯定透光的回应正确。"),
}
ANNOUNCEMENTS = {
    "list08": (376, "Rehearsal notice. Please leave the platform before the technician dims the lights. The exit signs will remain illuminated. The orchestra will begin once the safety officer confirms that everyone is seated.", "排练通知。请在技术员调暗灯光前离开平台。出口标志会持续亮着。安全员确认所有人入座后，管弦乐队才开始。", "What should staff do before the lights are dimmed?", ["Leave the platform.", "Remove the exit signs.", "Lock all the doors.", "Start moving heavy equipment."]),
    "list01": (36, "Delivery notice. The expressway will close for maintenance at noon. Please unload the produce before then and keep the loading bay clear.", "送货通知。高速公路中午封闭检修。请在此之前卸下农产品，并保持装卸区畅通。", "Why should unloading finish before noon?", ["The expressway will close.", "The event has been cancelled.", "The farm has no produce.", "The visitors are leaving by sea."]),
    "list02": (66, "Travel update. Our driver is replacing a damaged tyre. While we wait, the animal centre guide will lead a short visit. We expect to resume the journey in twenty minutes.", "行程更新。司机正在更换受损轮胎。等候时，动物中心导游将带大家作短暂参观。预计二十分钟后继续出发。", "What caused the delay?", ["A damaged tyre.", "A cancelled diploma.", "An empty canteen.", "A missing poem."]),
    "list03": (116, "Street notice. The funeral procession will pass along the main street before the festival parade. Please wait at the community centre until the route is clear.", "街道通知。送葬队伍将先于节庆游行通过主街。请在社区中心等候，直至路线空出来。", "Which group will pass first?", ["The funeral procession.", "The festival parade.", "The school choir.", "The delivery vans."]),
    "list04": (191, "Safety notice. Everyone working on the raised platform must wear a safety harness. Ground-level visitors should remain behind the marked line until installation is complete.", "安全通知。在高架平台工作的人必须穿安全带。地面的访客应留在标线之后，直到安装完成。", "What must platform workers wear?", ["A safety harness.", "A theatre costume.", "A cotton apron only.", "A wool scarf."]),
    "list05": (243, "Weather update. The auxiliary power system is operating after a storm interrupted the main supply. Indoor exhibits remain open, but outdoor activities are postponed.", "天气更新。风暴中断主电源后，辅助电源系统已投入运行。室内展项仍开放，室外活动延期。", "What is supplying power now?", ["The auxiliary system.", "A new river dam.", "The visitors' vehicles.", "The museum's old map."]),
    "list06": (280, "Finance update. The lighting supplier will invoice us in foreign currency. We plan to hedge against exchange-rate changes using a forward contract. The delivery date remains unchanged.", "财务更新。灯具供应商将以外币开票。我们计划通过远期合约对冲汇率变化，交货日期不变。", "Why will the team use a forward contract?", ["To hedge against currency risk.", "To replace the supplier's lamps.", "To cancel the opening.", "To trim the garden hedge."]),
    "list07": (302, "Visitor notice. Heavy rain has made the path beside the sheer cliff unsafe. Today's outdoor talk will take place inside the gallery. Please remain behind the barriers.", "游客通知。暴雨使陡崖旁的小路变得不安全。今天的室外讲解将改在展厅举行，请留在护栏以内。", "Why has the outdoor talk moved inside?", ["The path beside the cliff is unsafe.", "The curtains have been sold.", "The gallery has closed.", "The visitors requested a longer hike."]),
}


def build():
    extra = {}
    extra_path = ROOT / 'data-source/learning-exams-extra.json'
    if extra_path.exists():
        extra = json.loads(extra_path.read_text(encoding='utf-8'))
        for name, table in [('photo', PHOTO), ('responses', RESPONSES), ('announcements', ANNOUNCEMENTS)]:
            table.update(extra.get(name, {}))
    lists = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "public/data").glob("list*.json"))]
    words = {w["id"]: w for row in lists for w in row["items"]}
    authored = json.loads((ROOT / "data-source/learning-stories.json").read_text(encoding="utf-8"))
    reviewed_roots = {row["wordId"]: row for row in json.loads((ROOT / "data-source/learning-roots.json").read_text(encoding="utf-8"))}
    root_lessons = {row['wordId']: row for row in json.loads((ROOT / 'data-source/roots-lessons.json').read_text(encoding='utf-8'))['lessons']}
    outputs = {}
    for vocab in lists:
        lid = vocab["id"]
        source = authored[lid]
        scenes = []
        for n, scene in enumerate(source["scenarios"], 1):
            sid = f"{lid}-scene{n:02d}"
            lines = [dict(id=f"{sid}-line{k:02d}", speaker=str(k % 2 + 1), en=sentence(line[0]), zh=line[1],
                          wordIds=[wid(number) for number in line[2]], scene=scene["title"])
                     for k, line in enumerate(scene["lines"])]
            ids = list(dict.fromkeys(word_id for line in lines for word_id in line["wordIds"]))
            scene_images = words[wid(scene['image'])]['images']
            scenes.append(dict(id=sid, title=scene["title"], kind=scene["kind"],
                               **({'image': scene_images[0]['src']} if scene_images else {'imagePending': True}),
                               lines=lines, notes=[dict(wordId=i, text=f"{words[i]['meaning']}。常用搭配 {words[i]['collocation']['en']}，对应 {words[i]['collocation']['zh']}。") for i in ids],
                               questions=[scene["question"]]))
        roots = []
        for word in vocab["items"]:
            roots.append(reviewed_roots.get(word["id"], dict(
                wordId=word["id"], reviewed=False, parts=[dict(text=word["word"], kind="whole", meaning="完整词形")],
                etymology="", mnemonic=f"{word['word']} 表示{word['meaning']}。常用搭配：{word['collocation']['en']}（{word['collocation']['zh']}）。",
                relatives=[], synonyms=[], antonyms=[], sources=[])))
            roots[-1]['mnemonic'] = root_lessons[word['id']]['text']
        qs = [cloze(word) for word in vocab["items"]]
        number, statement, wrong = PHOTO[lid]
        options = [statement] + wrong
        photo_notes = extra.get('photoNotes', {}).get(lid, {})
        photo_translations = photo_notes.get('optionTranslations', [''] * len(options))
        assert len(photo_translations) == len(options), f'{lid}: mismatched photograph option translations'
        transcript = [dict(id=f"{lid}-photo-audio-{n}", speaker="1", en=f"{chr(65+n)}. {text}", zh=photo_translations[n], wordIds=[wid(number)] if n == 0 else []) for n, text in enumerate(options)]
        pending_parts = []
        if words[wid(number)]['images']:
            qs.append(question(lid + "-p1", 1, "Which statement best describes the photograph?", options, 0, photo_notes.get('translation', '选择最符合照片的陈述。'),
                           photo_notes.get('explanation', f"照片中的活动与 {words[wid(number)]['word']}（{words[wid(number)]['meaning']}）相符。其他选项描述了画面中没有的主要活动。"),
                               [wid(number)], transcript=transcript, image=words[wid(number)]["images"][0]["src"]))
        else:
            pending_parts.append(1)
        number, prompt, options, zh, reason = RESPONSES[lid]
        transcript = [dict(id=lid+"-response-question", speaker="1", en=prompt, zh=zh, wordIds=[wid(number)])]
        transcript += [dict(id=f"{lid}-response-{n}", speaker="2", en=f"{chr(65+n)}. {text}", zh="", wordIds=[]) for n, text in enumerate(options)]
        qs.append(question(lid+"-p2", 2, "Choose the best response to the spoken question.", options, 0, zh, reason, [wid(number)], transcript=transcript))
        business = next(scene for scene in scenes if "TOEIC" in scene["kind"])
        q = business["questions"][0]
        related = list(dict.fromkeys(i for line in business["lines"] for i in line["wordIds"]))
        qs.append(question(lid+"-p3", 3, q["prompt"], q["options"]+["None of these arrangements is mentioned."], q["answer"],
                           " ".join(line["zh"] for line in business["lines"]), q["explanation"], related, transcript=business["lines"], tested=[]))
        number, en, zh, prompt, options = ANNOUNCEMENTS[lid]
        qs.append(question(lid+"-p4", 4, prompt, options, 0, zh, "根据通知中的明确说明选择，注意所给词汇在实际安排中的含义。",
                           [wid(number)], transcript=[dict(id=lid+"-announcement",speaker="1",en=en,zh=zh,wordIds=[wid(number)])]))
        first = next(line for line in business["lines"] if line["wordIds"])
        target = words[first["wordIds"][0]]
        match = pattern(target["word"]).search(first["en"])
        if not match:
            raise ValueError("Part 6 target not in line: " + lid)
        blanked = first["en"][:match.start()] + "____" + first["en"][match.end():]
        passage = "Internal meeting record\n" + "\n".join(source["characters"][int(line["speaker"])-1]["name"] + ": " + (blanked if line["id"] == first["id"] else line["en"]) for line in business["lines"])
        qs.append(question(lid+"-p6",6,"Choose the word that completes this meeting record.",choices(target,match[0]),0,
                           " ".join(line["zh"] for line in business["lines"]),f"此处需要 {match[0]}，结合上下文理解 {target['meaning']}。",related,passage=passage,tested=[target["id"]]))
        last = scenes[-1]
        q = last["questions"][0]
        related = list(dict.fromkeys(i for line in last["lines"] for i in line["wordIds"]))
        qs.append(question(lid+"-p7",7,q["prompt"],q["options"]+["The message gives no relevant information."],q["answer"],
                           " ".join(line["zh"] for line in last["lines"]),q["explanation"],related,
                           passage="Team chat\n"+"\n".join(source["characters"][int(line["speaker"])-1]["name"]+": "+line["en"] for line in last["lines"]),tested=[]))
        outputs[lid] = dict(schemaVersion=1,listId=lid,reviewed=True,roots=roots,
                            dialogues=[dict(id=lid+"-dialogue",title=source["title"],setting=source["setting"],characters=source["characters"],lines=[line for scene in scenes for line in scene["lines"]])],
                            scenarios=scenes,toeic=qs,
                            notes=["对话、场景及理解题为本项目原创内容，配图复用现有词汇图片。", "自动 Part 5 补句题使用原始例句和实际词形，已做结构与覆盖校验，仍需教学编辑校审。",
                                   f"已核查词源 {sum(row['reviewed'] for row in roots)}/{len(roots)}，其余提供例句联想并明确显示待校审。",
                                   "覆盖以稳定 wordId 关联，词形计数只检查英语正文，TOEIC 实际考查单独统计 testedWordIds。"])
        if pending_parts:
            outputs[lid]['pendingParts'] = pending_parts
            outputs[lid]['notes'].append('Part 1 图片题等待配图，当前 Part 2–7 可用。')
    for lid, data in outputs.items():
        target = ROOT / "public/data/learning" / f"{lid}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built {len(outputs)} lists, {sum(len(d['scenarios']) for d in outputs.values())} scenarios, {sum(len(d['toeic']) for d in outputs.values())} questions")


if __name__ == "__main__":
    build()
