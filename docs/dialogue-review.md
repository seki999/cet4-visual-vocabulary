# 对话记忆复核（2026-12-12）

逐条复核当前对话记忆页面全部 8 个 List 的 387 组八行学习内容。修改 45 组，保留全部单词与独立义项、原始音标、单次单词朗读及播放格式。

修改包括：

- 让问句与回答直接衔接，如 bare 的穿鞋问答、scold 的反应问答、timber 的经济支撑问答。
- 修正或细化意义：Christmas cracker 为圣诞纸质拉炮，sheer drop 为直落的断崖，名词 coronary 在本对话中指心脏病发作。
- 改善英语搭配和表达，如 Aesop's fables、a lack of funding、blur the work-life boundary；原油义项用名词 crude 本身练习。
- 精简近似重复搭配，修正重复中文释义和生硬翻译。全量检查未发现完全相同的问答组合；保留不同义项所需的独立问答。
- 保持每组 2–4 个中英文一一对应的搭配、英文回答不超过 7 词且包含目标词或其屈折形式。

词义查证参考：

- [Cambridge: blur](https://dictionary.cambridge.org/us/dictionary/english/blur)
- [Cambridge: Christmas cracker](https://dictionary.cambridge.org/dictionary/english/christmas-cracker)
- [Cambridge: crude](https://dictionary.cambridge.org/dictionary/english/crude)
- [Merriam-Webster: coronary](https://www.merriam-webster.com/dictionary/coronary)

`data-source/dialogue-lessons.json` 是八行对话的统一编辑来源，通过 wordId 对应原始词汇。修改前后字段记录在 `data-source/dialogue-review-changes.json`。生成命令：

```powershell
python scripts/generate_dialogue_lessons.py
python scripts/test_dialogue_lessons.py
python scripts/validate_memory.py dialogue
```

第十八组生成器也读取该来源，重新生成不会恢复旧对话。自定义浏览器草稿继续保留，清空自定义文本后可使用网站内置新版。

同时调整所有学习页面共用的 List 切换区：标题独占一行，上一组、下拉菜单、下一组三项同高并对齐；360、768、1440 像素下检查布局、首尾禁用、前后切换和下拉跳转。
