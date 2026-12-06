import { audioItem } from "./data";
import type { AudioItem, PlaybackSettings } from "./types";

export const rootsTypes = ["rootsWord3", "rootsExplanation", "customEn", "customZh"];
export const rootsPrompt = "当我提供一组英语单词时，请你作为一名专业的英语词根词缀教学专家，按照输入顺序，逐个讲解每个单词的词性、中文含义、词根、前缀、后缀、词源及记忆方法。\n\n每个单词严格按照以下两行对话格式输出：\nSpeaker 1: \"单词\",\"单词\",\"单词\"\nSpeaker 2: 词性，中文含义。词根词缀拆解及含义。单词的构成逻辑。词源解释。同根词或相关单词联想。简明记忆方法。\n\n具体要求：\n1. Speaker 1 只朗读英文单词，连续重复三次，使用英文双引号和英文逗号。\n2. Speaker 2 使用自然、通俗易懂的中文进行讲解。\n3. 如果单词包含前缀、词根或后缀，分别说明其拼写、含义及构词作用。\n4. 解释各个组成部分如何结合形成单词的整体含义。\n5. 如果单词不能进行合理的词根词缀拆解，则讲解其真实词源、历史演变或复合词构成，不得强行拆解。\n6. 尽可能提供2至3个常见同根词或使用相同词缀的单词，并说明中文含义。\n7. 如果无法找到实用的同根词，可以提供相关词汇，但必须明确区分同根词和相关词。\n8. 最后提供一个简单、生动、容易记忆的联想方法。\n9. 必须区分真实词源与人为设计的记忆联想，禁止编造词根、词缀和词源。\n10. 对于存在多个常用含义的单词，说明这些含义之间的联系。\n11. 每个单词的中文讲解控制在80至180个汉字左右，适合通过声音反复收听和记忆。\n12. 讲解时尽量使用自然的口语表达，避免大量特殊符号影响语音朗读。\n13. 严格保持每个单词两行的格式，不得增加额外的 Speaker 行。\n14. 保持输入单词的原始顺序，不遗漏任何单词，不擅自删除重复单词。\n15. 不输出标题、编号、表格、Markdown标记、开场白、总结或其他无关内容。\n16. 不需要输出国际音标和例句。\n直接输出可供双人语音朗读程序使用的纯文本内容。\n\n示例：\nSpeaker 1: \"volcano\",\"volcano\",\"volcano\"\nSpeaker 2: 名词，火山。这个单词没有适合直接拆解的现代英语词根词缀。它源自意大利语，并与古罗马火神 Vulcan 的名字有关。相关词汇有 volcanic，火山的；volcanism，火山作用；volcanology，火山学。记忆时可以想象火神居住在山中，一旦发怒，岩浆就会喷涌而出。\nSpeaker 1: \"predict\",\"predict\",\"predict\"\nSpeaker 2: 动词，预测，预言。前缀 pre 表示在前、提前，词根 dict 表示说。提前说出将要发生的事情，就是预测。同根词有 dictate，口述或命令；contradict，反驳；dictionary，词典。记住 pre 是提前，dict 是说，提前说就是预测。\nSpeaker 1: \"transportation\",\"transportation\",\"transportation\"\nSpeaker 2: 名词，运输，交通运输。前缀 trans 表示跨越、从一处到另一处，词根 port 表示搬运，后缀 ation 构成名词，表示行为或过程。把人或物品从一个地方搬运到另一个地方，就是运输。同根词有 import，进口；export，出口；portable，便携的。\nSpeaker 1: \"disintegrate\",\"disintegrate\",\"disintegrate\"\nSpeaker 2: 动词，瓦解，分解，崩溃。前缀 dis 表示分离或相反，integrate 表示使成为一个整体，其词源与完整的概念有关。将一个完整的事物分离开来，就是瓦解。同根词有 integrity，完整性或正直；integration，整合；integral，构成整体所必需的。想象一座完整的建筑逐渐分解成许多碎片。\nSpeaker 1: \"cornerstone\",\"cornerstone\",\"cornerstone\"\nSpeaker 2: 名词，基石，基础。这个单词由 corner 和 stone 两个独立单词构成。corner 表示角落，stone 表示石头。原意是建筑物角落的重要基石，后来引申为某种制度、理论或事业的重要基础。相关复合词有 milestone，里程碑；headstone，墓碑；touchstone，试金石。想象一座建筑依靠角落的基石保持稳定。";

export function parseRoots(text: string, settings: PlaybackSettings) {
  const lines = text.split(/\r?\n/).map((raw, index) => {
    const match = raw.match(/^\s*Speaker\s*([12])\s*[:：]\s*/i);
    return { index, speaker: match?.[1] as "1" | "2" | undefined,
      body: raw.slice(match?.[0].length ?? 0).trim() };
  }).filter(row => row.body && !row.body.startsWith("```"));
  const items: AudioItem[] = [];
  let groups = 0, unmatched = 0;
  for (let i = 0; i < lines.length;) {
    const first = lines[i], second = lines[i + 1];
    const parts = first.body.split(/[,，]/).map(part => part.trim().replace(/^["“]|["”]$/g, ""));
    const word = parts[0];
    if (first.speaker === "1" && second?.speaker === "2" &&
        parts.length === 3 && word && parts.every(part => part === word)) {
      const group = "roots-group-" + first.index;
      items.push({
        ...audioItem("custom-" + first.index, first.body, settings.accent, "rootsWord3", settings, group, "1"),
        speechText: word, repeatCount: 3, repeatPauseMs: settings.gap,
      }, {
        ...audioItem("custom-" + second.index, second.body, "zh-CN", "rootsExplanation", settings, group, "2"),
        repeatCount: 1, pauseAfterMs: settings.wordGap,
      });
      groups++;
      i += 2;
    } else {
      const zh = /\p{Script=Han}/u.test(first.body);
      items.push(audioItem("custom-" + first.index, first.body, zh ? "zh-CN" : settings.accent,
        zh ? "customZh" : "customEn", settings, undefined, first.speaker));
      unmatched++;
      i++;
    }
  }
  return { items, groups, unmatched };
}
