"""Author sense and collocation diagrams, plus suitable existing 3D models, for workbook 19."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Only reuse models that actually depict the object; anatomical concepts use labeled diagrams.
MODELS = {
    390: ('meat', '鸡胸肉', '#e8b995'), 391: ('face', '眉部与额头', '#e9b89b'),
    393: ('chest', '带盖木箱', '#996540'), 398: ('face', '眉毛与表情', '#e9b89b'),
    399: ('person', '需要休息的员工', '#4c7bb2'), 403: ('horse', '行走困难的马', '#9a704e'),
    405: ('chair', '坐姿时把孩子放在腿上', '#936d46'), 409: ('hands', '掌心托着小物件', '#e9b89b'),
    413: ('hands', '连接手与前臂的手腕', '#e9b89b'), 415: ('deer', '雄鹿', '#9a704e'),
    419: ('coil', '卷绕的铜线', '#b87333'), 422: ('fitting', '镍合金部件', '#adb2bb'),
    425: ('book', '冲动买下的书', '#e0a64a'), 426: ('generator', '发送电信号的装置', '#4c7bb2'),
    427: ('book', '学习字母表', '#4c7bb2'), 432: ('book', '叙述一段故事', '#e0a64a'),
    440: ('bucket', '装有水泥混合料的桶', '#888888'), 451: ('frame', '坚硬的金属框架', '#999999'),
    453: ('plane', '飞机上的过道座位', '#e6e9ed'), 454: ('house', '建筑间的小巷', '#cfb38a'),
    455: ('plane', '飞机内的洗手间', '#e6e9ed'), 456: ('thermometer', '摄氏温度读数', '#e26450'),
    457: ('shirt', '尚未晾干的衣服', '#4c7bb2'), 459: ('grass', '草叶上的晨露', '#4d9c5e'),
    460: ('fog', '遮挡远处景物的薄雾', '#b5bfca'), 463: ('thermometer', '测量温度的仪器', '#e26450'),
}
MORPHS = {
    'eyebrow': [('eye', 'base', '眼睛'), ('brow', 'base', '眉部')],
    'coinage': [('coin', 'base', '硬币；造词'), ('-age', 'suffix', '构成名词')],
    'heartfelt': [('heart', 'base', '心'), ('felt', 'base', 'feel 的过去分词')],
    'hardship': [('hard', 'base', '艰难的'), ('-ship', 'suffix', '状态')],
    'irrational': [('ir-', 'prefix', '不'), ('rational', 'base', '理性的')],
    'rainbow': [('rain', 'base', '雨'), ('bow', 'base', '弓形')],
    'thermometer': [('thermo-', 'prefix', '热；温度'), ('-meter', 'suffix', '测量仪器')],
}


def build():
    for path in sorted((ROOT / 'public/data').glob('list*.json')):
        vocab = json.loads(path.read_text(encoding='utf-8'))
        rows = {}
        for word in vocab['items']:
            number = int(word['id'][1:])
            if not 388 <= number <= 463:
                continue
            flow = dict(id='meaning', template='flow', nodes=[
                dict(id='word', text=word['word'], zh=word['meaning']),
                dict(id='collocation', text=word['collocation']['en'], zh=word['collocation']['zh']),
                dict(id='context', text=word['example']['en'], zh=word['example']['zh'])],
                edges=[dict(**{'from':'word','to':'collocation'}, label='本义项常用搭配'),
                       dict(**{'from':'collocation','to':'context'}, label='句中应用')])
            scenes, intro = [flow], ['meaning', 0]
            if number in MODELS:
                kind, label, color = MODELS[number]
                scenes.append(dict(id='object', template='object3d', models=[dict(id='focus', kind=kind, pos=[0,0,0], label=label,
                    info=word['collocation']['zh'], options=dict(color=color))], beats=[dict(focus='focus', caption=word['collocation']['en'])]))
                intro = ['object', 0]
            elif word['word'] in MORPHS:
                parts = MORPHS[word['word']]
                scenes.append(dict(id='form', template='morph', base=word['word'],
                    parts=[dict(text=t,kind=k,meaning=m) for t,k,m in parts],
                    steps=[dict(result=word['word'],rule=' + '.join(t for t,_,_ in parts),highlight=word['word'])]))
                intro = ['form', 0]
            rows[word['id']] = dict(scenes=scenes, binds=[['', 'meaning', 0]], intro=intro)
            if number in MODELS:
                rows[word['id']]['emblem'] = MODELS[number][0]
        if rows:
            target = ROOT / 'data-source/visual/group19' / (path.stem + '.json')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Authored visual scenes for all 76 new sense records.')


if __name__ == '__main__':
    build()
