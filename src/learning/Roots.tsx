import { useMemo } from "react";
import type { List } from "../types";
import type { LearningData } from "./types";
import { useLearningProgress } from "./progress";
import { audioItem } from "./data";
import { PlayerPanel, useLearningPlayer } from "./Player";
import { WordHeading, WordActions } from "./components";

export function Roots({ list, data }: { list: List; data: LearningData }) {
  const settings = useLearningProgress((state) => state.settings);
  const queue = useMemo(
    () =>
      list.items.flatMap((word) => {
        const entry = data.roots.find((row) => row.wordId === word.id);
        if (!entry) return [];
        const values: [string, string, boolean][] = [
          ["word", word.word, false],
          [
            "parts",
            entry.parts
              .map((part) => part.text + " " + part.meaning)
              .join("；"),
            true,
          ],
          ["etymology", entry.etymology, true],
          ["mnemonic", entry.mnemonic, true],
          ["relatives", entry.relatives.join(", "), false],
          ["synonyms", entry.synonyms.join(", "), false],
          ["antonyms", entry.antonyms.join(", "), false],
          ["example", word.example.en, false],
          ["exampleZh", word.example.zh, true],
        ];
        return values
          .filter(([, text]) => text)
          .map(([type, text, zh]) =>
            audioItem(
              `${word.id}-root-${type}`,
              text,
              zh ? "zh-CN" : settings.accent,
              type,
              settings,
              word.id,
            ),
          );
      }),
    [data, list, settings],
  );
  const control = useLearningPlayer(queue, list.id + ":roots");
  return (
    <>
      <p>
        已校审词源 {data.roots.filter((row) => row.reviewed).length} /{" "}
        {list.items.length}
        。没有可靠拆解依据的词保留完整词形，未校审条目使用原例句联想记忆。
      </p>
      <div className="learning-study" hidden={settings.hiddenText}>
        {list.items.map((word) => {
          const entry = data.roots.find((row) => row.wordId === word.id);
          return (
            <section className="learning-card" key={word.id}>
              <WordHeading
                word={word}
                idPrefix={word.id + "-root"}
                activeType={
                  control.active?.wordId === word.id
                    ? control.active.contentType
                    : undefined
                }
              />
              {entry ? (
                <>
                  <div className="word-structure" aria-label="单词构词结构">
                    {entry.parts.map((part, n) => (
                      <div key={n}>
                        <small>
                          {
                            {
                              prefix: "前缀",
                              root: "词根",
                              suffix: "后缀",
                              whole: "完整词形",
                            }[part.kind]
                          }
                        </small>
                        <strong>{part.text}</strong>
                        <span>{part.meaning}</span>
                      </div>
                    ))}
                  </div>
                  <p
                    className={entry.reviewed ? "" : "missing-content"}
                    id={`learning-${word.id}-root-etymology`}
                  >
                    词源 ·{" "}
                    {entry.etymology ||
                      "尚未核实，暂不推断历史拆解。以下是基于原始搭配和例句的记忆方法。"}
                  </p>
                  <p id={`learning-${word.id}-root-mnemonic`}>
                    联想 · {entry.mnemonic}
                  </p>
                  <div className="word-relations" aria-label="词汇关系图">
                    <div>
                      同源 / 派生词
                      <br />
                      {entry.relatives.join(" · ") || "待校审"}
                    </div>
                    <strong>{word.word}</strong>
                    <div>
                      同义词
                      <br />
                      {entry.synonyms.join(" · ") || "待校审"}
                      <br />
                      反义词
                      <br />
                      {entry.antonyms.join(" · ") ||
                        (entry.reviewed ? "无直接反义词" : "待校审")}
                    </div>
                  </div>
                  <p>{word.example.en}</p>
                  <p>{word.example.zh}</p>
                  <p>
                    {entry.sources.map((source) => (
                      <a
                        key={source.url}
                        href={source.url}
                        target="_blank"
                        rel="noreferrer"
                      >
                        {source.title} ↗{" "}
                      </a>
                    ))}
                  </p>
                  <button
                    onClick={() =>
                      control.play(
                        Math.max(
                          0,
                          control.queue.findIndex(
                            (row) => row.wordId === word.id,
                          ),
                        ),
                      )
                    }
                  >
                    朗读此词内容
                  </button>
                  <WordActions word={word} mode="roots" />
                </>
              ) : (
                <>
                  <p className="missing-content">
                    词源与词根拆解尚未校审。当前采用完整词形和原例句记忆，暂无已确认的同源词、同反义词资料。
                  </p>
                  <p>
                    {word.collocation.en} · {word.collocation.zh}
                  </p>
                  <p>{word.example.en}</p>
                  <p>{word.example.zh}</p>
                </>
              )}
            </section>
          );
        })}
      </div>
      <PlayerPanel
        control={control}
        types={[...new Set(queue.map((item) => item.contentType))]}
      />
    </>
  );
}
