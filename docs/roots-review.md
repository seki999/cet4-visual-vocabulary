# 词根词缀讲解复核（2026-12-12）

范围：全部 8 个 List、387 条义项记录、每个 List 内共 250 个首次出现的单词讲解。逐条检查词义、构词、相关词、搭配及中文表达。保留所有义项、音标、图片与其他学习模式。

同一 List 的 137 条后续同词义项，删除再次出现的公共讲解，只保留该义项的意思和搭配。跨 List 的讲解保持独立，以便单独学习。原有重复定义和冗长复习套话也已精简。

重点纠正 bachelor 的现行词义、boredom 的构词、recite 的朗读范围、bolt upright 的意思、radar 的缩略形式、chorus 与独唱副歌的关系；同时改写不自然的表达。Christmas cracker 讲解明确为纸质拉炮。记忆联想与历史来源分开表达。

查证来源（相关改写保存在 authoring 数据的 sources 字段）：

- [Merriam-Webster: bachelor](https://www.merriam-webster.com/dictionary/bachelor)、[recite](https://www.merriam-webster.com/dictionary/recite)、[coronary](https://www.merriam-webster.com/dictionary/coronary)、[chorus](https://www.merriam-webster.com/dictionary/chorus)
- [Etymonline: boredom](https://www.etymonline.com/word/boredom)、[submerge](https://www.etymonline.com/word/submerge)、[loophole](https://www.etymonline.com/word/loophole)、[radar](https://www.etymonline.com/word/radar)
- [Cambridge: bolt upright](https://dictionary.cambridge.org/us/dictionary/english/bolt-upright)
- [American Heritage: calorie](https://ahdictionary.com/word/search.html?q=calorie)、[sheer](https://www.ahdictionary.com/word/search.html?q=sheer)

统一编辑源为 `data-source/roots-lessons.json`，通过稳定 wordId 对应原词汇。`sharedWith` 指向当前 List 中第一次出现的义项。`data-source/roots-review-changes.json` 保留修改前后文本，便于复核。本次是学习讲解复核，不将所有历史词源标记为已认证；结构化数据既有 reviewed 标志保持原状。

更新后运行：

```powershell
python scripts/generate_roots_lessons.py
python scripts/generate_learning.py
python scripts/test_roots_lessons.py
python scripts/validate_memory.py
python scripts/validate_learning.py
```

第十八组生成器同样读取此统一来源，不会恢复旧的重复段落。用户自行编辑并保存在浏览器内的草稿继续保留；清空自定义内容后使用网站新版内置讲解。
