# 六维记忆系统

## 入口与部署

保留原阅读页与原始 7 个 List、303 条词汇和全部图片。每个 List 新增六张入口卡片。
独立入口为 `/#/learn/list01`，模式为 `listening`、`speaking`、`roots`、`dialogue`、`scenarios`、`toeic`，报告为 `report`。替换 List ID 即可访问其他 List。

沿用 Vite 相对资源路径与 HashRouter，GitHub Pages 无须服务器重写。执行 `pnpm install --frozen-lockfile`、`pip install -r requirements.txt`、`pnpm build`；推送 main 后现有 Deploy GitHub Pages 工作流校验数据、构建并发布 dist。地址：https://seki999.github.io/cet4-visual-vocabulary/#/learn/list07

## 文件与数据生成

- `src/learning/`：六种共享页面、导航、播放器、录音、评价接口、进度、备份与报告。
- `src/speech.ts`：原播放器兼容适配器，与新页面共享队列核心及全局朗读所有权。
- `src/App.tsx`：新增入口与延迟加载路由，原页面继续可用。
- `public/data/list*.json`：原始词汇唯一数据源，没有改动；扩展数据通过稳定 wordId 关联。
- `data-source/learning-stories.json`、`learning-roots.json`：可编辑内容源。
- `scripts/generate_learning.py`：构建静态学习数据。
- `public/data/learning/list*.json`：每个 List 的结构化词源、对话、场景与题库。
- `schemas/learning.schema.json`：JSON Schema；`scripts/validate_learning.py` 校验引用、图片、英文实际覆盖、实际考查与题型。
- `docs/learning-coverage.json`：303 条记录的逐词覆盖与次数报告。
- `tests/learning.test.ts`、`tests/browser/learning.spec.ts`：新增自动化测试。

完整数据生成示例见 `public/data/learning/list07.json`，对应源内容见上述两个 data-source 文件的 list07 条目。新增内容时，先使用原词汇 wordId 编写成对英文/中文结构化台词，再填写场景问题、词源来源与教学解释。每个 List 至少七个场景且一个 business 场景；每个词须出现在真实英文内容并明确关联对应词义 ID。题目的 wordIds 表示相关词，testedWordIds 仅记录实际考查或应用的词。不要仅靠标题或中文译文声称覆盖。

运行 `pnpm learning:generate` 后执行 `pnpm learning:validate`。校验不会证明叙事质量或词源真实性，提交前仍须进行教学与来源校审。禁止为无法拆分的词编造前后缀；只将有依据的词源标为 reviewed。

## 当前内容覆盖与限制

|范围|结果|
|---|---|
|List / 词条|7 / 303|
|结构化连续对话|7，英文覆盖 303/303|
|场景|49，每 List 7 个，英文覆盖 303/303|
|原创练习|345，所有 List 均有 Part 1–7，实际考查覆盖 303/303|
|词源校审|List07 三个 sheer 义项已提供来源；其余 300 条待补充可靠词源|
|题库校审|45 道已校审；300 道从原例句生成的 Part5 补句题明确标注待教学校审|

List07 为完整示例。其他 List 的词源页提供原例句、搭配和整词联想，不显示虚构词源、同源词或反义词。场景图片复用已有学习图片，并非新生成的场景插画。覆盖率包含同词不同义项的稳定 ID 检查，不把重复拼写合并。

## 播放、录音与保存

所有页面复用结构化 QueuePlayer，支持双角色、过滤、循环、重复、间隔、暂停继续与播放位置；原阅读页使用同一核心。Space 播放/暂停，左右方向键切换，Esc 停止（输入框中不触发）。过滤只生成 speechText，不修改原数据。词性默认只显示。

LocalStorage `cet4-learning-v1` 保存六维进度、设置、日期、最近 2000 次跟读与 300 次考试。IndexedDB `cet4-practice-audio` 保留最近 100 份录音。ZIP 备份含进度、设置、主题及可用录音；导入前验证，按时间合并词条并对历史去重。原阅读页存储保持独立。

录音需要 HTTPS 或 localhost，以及明确的麦克风同意。录音保留在浏览器，原生识别可能向浏览器厂商发送音频。浏览器不支持识别时允许录音回听和手动转写；权限、网络、无声错误提供提示。评价仅比较参考文本与识别转写，不代表专业发音分数。

`PronunciationAssessmentProvider` 预留专业引擎接口，目前未接入 Azure 等服务。将来接入时必须由受保护的服务端代理调用，凭据留在服务端，并另行说明第三方上传与征求同意。基础学习不依赖收费 AI API。

## 验证

执行 `pnpm test`、`pnpm test:browser -- --workers=2`、`pnpm typecheck`、`pnpm lint`、`pnpm build`、`pnpm learning:validate`。

原有 25 项浏览器回归通过，新增测试覆盖全部 42 路由、移动布局、深浅主题、播放器切换与暂停、考试隐藏与恢复、权限拒绝、ZIP 恢复、角色扮演与到时交卷。录音测试使用真实 MediaRecorder 配合 Chromium 模拟麦克风，识别结果和 TTS 使用可控模拟服务，以验证生命周期和失败处理。单元测试 33 项覆盖原功能及队列、过滤、近似评价、考试评分和复习周期。

真实扬声器音色、物理麦克风与浏览器厂商在线识别、Android/Edge 真机兼容性仍需人工验收；自动测试不等同于已在这些设备完成实测。TOEIC 题型为本站原创练习，并非官方试卷或官方分数。
