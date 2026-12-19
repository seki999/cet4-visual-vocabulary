# 第十九组导入与当前交付状态

76 条词义按 Excel 原顺序导入为 v000388–v000463。List08 从 37 条补至 50 条，List09 新增 50 条，List10 新增 13 条，全站合计 10 个 List、463 条。九个原始字段逐项核对；原有 387 条词汇（含图片引用）与四种记忆文本前缀均通过哈希校验，未被覆盖。

## 配图：76 张全部完成

v000388–v000463 的 76 条例句均已使用内置 image_gen 独立生成照片并逐图查看。图片转换为 2100×900、WebP quality85，保存于 `public/images/list08/`、`public/images/list09/` 和 `public/images/list10/`。此前待补的 36 张已全部完成，无缺图条目。再次逐图复核后保留 71 张，重生成 5 张并改用 -v2 文件名，详见 [逐图复核报告](group19-image-rereview.md)。

全部文件约 14.88 MiB，单张约 64–492 KiB，未人为填充文件。完整提示词、内置工具原图路径和最终哈希见 `vocabulary-images-group19.json`，逐图结果见 `group19-image-review.json`。迎新规则图以面向成年新生的行为守则讲解呈现，清楚表达禁止欺凌式迎新。

List10 的 TOEIC Part1 已补齐飞机过道座位照片、四个听力选项、中译、正确答案和详细解析。所有 List 均提供 Part1–7，原先标为 pending 的 10 张结构化场景配图也已补齐。

## 学习内容

- 新增 76 个声音记忆五行模块，保留原音标显示和第一组三遍单词朗读。
- 新增 76 个构词、词形及联想讲解；同 List 同词的后续义项仅保留本义项和搭配。普通讲解不标为已核实历史词源。
- 新增 76 个八行短对话，每组两组对齐搭配，英文回答不超过七词，不显示词性标签。
- 新增 51 个 List 内按拼写归组的七场景模块，共 357 组双语场景，每词至少一组 TOEIC 商务场景。gut 跨 List08/09 分别支持独立学习。
- 新增 21 个结构化故事章节：List08 社区健康周末、List09 诊所和博物馆合作、List10 雨天迎新。全站共 84 章，每章有理解题。
- 全站 TOEIC 共 523 题，每个新词义均有实际考查；自动 Part5 保留待教学校审标记，全部 List 的 Part1–7 均可用。
- 为新增 76 条义项补充动态记忆：有据的构词拆解、义项与搭配关系图及适用的既有 3D 模型。全站 463 条动态场景通过结构与字幕绑定校验。

词形讲解参考：[appropriate](https://dictionary.cambridge.org/dictionary/english/appropriate)、[thermometer](https://www.etymonline.com/word/thermometer)。Excel 原例句保持原样。

## 编辑来源与再生成

`data-source/group19-dialogues.txt`、`group19-roots.json`、`group19-scenes.txt`、`group19-stories.json` 为离线编辑来源。图片提示词场景另存 `group19-image-scenes.json`。复用现有页面、播放器、导入及静态部署方式，无运行时付费 API 依赖。

```powershell
python scripts/build_group19_memory.py
python scripts/build_group19_visual.py
python scripts/generate_learning.py
python scripts/visual_author.py list08 list09 list10
node scripts/visual-data.ts generate list08 list09 list10
python scripts/validate_group19.py
python scripts/validate_memory.py
python scripts/validate_learning.py
node scripts/visual-data.ts validate
```

图片生成后用 `scripts/group19_images.py <wordId> <工具原图路径>` 登记，再逐图检查、更新审核状态并重建 learning 数据。现在校验要求第十九组全部 76 张已完成并审核通过，不能把缺图或未审核图片标为完成。

## 验证

Excel 九列比对、463 条数据检查、387 条既有数据及学习文本保护、76 张图片解码和唯一性、四模式格式、实际词汇考查覆盖、动态场景结构、48 项单元测试、ESLint 和生产构建均通过。浏览器检查覆盖全部 List 路由、内置文本、手机切换区、新 List、图片加载及 List10 图片题的学习和模拟考试评分；另检查 List08–10 动态记忆的全部播放步骤。

部署仍使用推送 main 后的 GitHub Actions / GitHub Pages。

本次导入额外运行 `python scripts/validate_group19.py --check-preserved` 与导入前快照对比。常规 CI 不锁死历史讲解和图片，未来仍可正常编辑旧词内容。
