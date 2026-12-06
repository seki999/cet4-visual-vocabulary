import { useEffect, useMemo, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { asset, type List, type Manifest } from "../types";
import { loadWords } from "../drafts";
import { modes, type LearningData } from "./types";
import { useLearningProgress } from "./progress";
import { audioItem, loadLearningData } from "./data";
import { PlayerPanel, useLearningPlayer } from "./Player";
import { listeningPrompt, listeningTypes, parseListening } from "./listeningFormat";
import { rootsPrompt, rootsTypes, parseRoots } from "./rootsFormat";
import { dialoguePrompt, dialogueTypes, parseDialogue } from "./dialogueFormat";
import { Dashboard, LearningReport } from "./Dashboard";
import { Speaking } from "./Speaking";
import { ScenarioLearning } from "./Scenarios";
import { ToeicPractice } from "./Toeic";
import "./learning.css";

async function resources(listId: string) {
  const response = await fetch(asset("data/manifest.json"));
  if (!response.ok) throw Error("无法加载词汇清单。");
  const manifest = (await response.json()) as Manifest;
  if (!manifest.lists.some((entry) => entry.id === listId))
    throw Error("此 List 不存在。");
  const [lists, data, drafts] = await Promise.all([
    Promise.all(
      manifest.lists.map(async (entry) => {
        const result = await fetch(asset(entry.file));
        if (!result.ok) throw Error("无法加载 " + entry.title);
        return result.json() as Promise<List>;
      }),
    ),
    loadLearningData(listId),
    loadWords(),
  ]);
  const merged = lists.map((list) => ({
    ...list,
    items: list.items.map((word) => {
      const draft = drafts.find((row) => row.id === word.id);
      return draft
        ? { ...draft, images: draft.images.length ? draft.images : word.images }
        : word;
    }),
  }));
  return { lists: merged, data };
}

function CustomText({ listId, mode, words = [] }: { listId: string; mode: string; words?: string[] }) {
  const key = "cet4-custom-text:" + listId + ":" + mode;
  const [text, setText] = useState(() => {
    try { return localStorage.getItem(key) ?? ""; } catch { return ""; }
  });
  const [error, setError] = useState("");
  const settings = useLearningProgress((state) => state.settings);
  const parsed = useMemo(() => mode === "listening" ? parseListening(text, settings) : mode === "roots" ? parseRoots(text, settings) : mode === "dialogue" ? parseDialogue(text, settings) : undefined, [mode, text, settings]);
  const queue = useMemo(() => {
    if (parsed) return parsed.items;
    let speaker: "1" | "2" = "1";
    return text.split(/\r?\n/).flatMap((raw, index) => {
      const match = raw.match(/^\s*Speaker\s*([12])\s*[:：]\s*/i);
      if (match) speaker = match[1] === "2" ? "2" : "1";
      const body = raw.slice(match?.[0].length ?? 0).trim();
      if (!body) return [];
      const ipa = /^(?:(?:UK|US)\s*)?\/[^/]+\/(?:\s*[,，·]?\s*(?:(?:UK|US)\s*)?\/[^/]+\/)*\s*$/i.test(body);
      const zh = /\p{Script=Han}/u.test(body);
      return [audioItem("custom-" + index, body, zh ? "zh-CN" : settings.accent,
        ipa ? "ipaUK" : zh ? "customZh" : "customEn", settings, undefined,
        match || /^\s*Speaker/i.test(text) ? speaker : zh ? "2" : "1")];
    });
  }, [text, settings, parsed]);
  const control = useLearningPlayer(queue, listId + ":" + mode);
  function change(value: string) {
    control.stop();
    setText(value);
    try { localStorage.setItem(key, value); setError(""); }
    catch { setError("浏览器存储失败，请复制内容自行备份。"); }
  }
  return <>
    <section className="learning-card" hidden={settings.hiddenText}>
      {(mode === "listening" || mode === "roots" || mode === "dialogue") && <details>
        <summary>{mode === "roots" ? "词根词缀记忆" : mode === "dialogue" ? "对话记忆" : "声音背单词"} · AI 内容生成提示词</summary>
        <pre style={{ whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>{mode === "roots" ? rootsPrompt : mode === "dialogue" ? dialoguePrompt : listeningPrompt}</pre>
        <button onClick={async () => {
          try { await navigator.clipboard.writeText((mode === "roots" ? rootsPrompt : mode === "dialogue" ? dialoguePrompt : listeningPrompt) + "\n\n本次单词：\n" + words.join("\n")); setError(""); }
          catch { setError("复制失败，请手动复制提示词。"); }
        }}>复制提示词和当前 List 单词</button>
      </details>}
      <label htmlFor="custom-learning-text">学习内容</label>
      <textarea id="custom-learning-text" value={text} rows={12}
        onChange={(event) => change(event.target.value)}
        style={{ width: "100%", boxSizing: "border-box", resize: "vertical" }} />
      <div className="learn-actions">
        <button disabled={!text} onClick={() => {
          if (window.confirm("清空当前页面的学习内容？")) change("");
        }}>清空</button>
        <small>支持 Speaker 1 / Speaker 2 格式；内容按 List 和学习模式保存在当前浏览器。</small>
      </div>
      {parsed && text.trim() && <p role="status">已识别 {parsed.groups} 组{mode === "roots" ? "两行" : mode === "dialogue" ? "八行" : "六行"}内容；{parsed.unmatched} 行非标准格式（按普通文本朗读）。{mode === "roots" ? "单词固定朗读3次，中文讲解朗读1次。" : mode === "dialogue" ? "音标仅显示，单词固定朗读3次；搭配和问答分别播放。" : "音标仅显示，单词固定朗读3次和6次。"}</p>}
      {parsed && "longAnswers" in parsed && Number(parsed.longAnswers) > 0 && <p role="status">有 {Number(parsed.longAnswers)} 组英文回答超过7词，请检查生成内容。</p>}
      {error && <p role="alert">{error}</p>}
      {queue.map((item) => <p key={item.id} id={"learning-" + item.id}
        className={control.state !== "idle" && control.active?.id === item.id ? "reading" : ""}>
        <button onClick={() => {
          const index = control.queue.findIndex((row) => row.id === item.id);
          if (index >= 0) control.play(index);
        }} disabled={!control.queue.some((row) => row.id === item.id)}>▶</button>
        {" Speaker " + item.speaker + ": " + item.displayText}
      </p>)}
    </section>
    <PlayerPanel control={control} types={mode === "listening" ? listeningTypes : mode === "roots" ? rootsTypes : mode === "dialogue" ? dialogueTypes : ["customEn", "customZh", "ipaUK"]} />
  </>;
}

function Workspace({ listId, mode }: { listId: string; mode: string }) {
  const navigate = useNavigate();
  const { theme, setTheme } = useLearningProgress();
  const [loaded, setLoaded] = useState<{ lists: List[]; data: LearningData }>();
  const [error, setError] = useState("");
  useEffect(() => {
    let alive = true;
    void resources(listId)
      .then((value) => {
        if (alive) setLoaded(value);
      })
      .catch((reason) => {
        if (alive) setError(String(reason));
      });
    return () => {
      alive = false;
    };
  }, [listId]);
  const list = loaded?.lists.find((row) => row.id === listId);
  const selected = modes.find((row) => row.id === mode);
  const index = loaded?.lists.findIndex((row) => row.id === listId) ?? -1;
  const route = (id: string) => `/learn/${id}${mode ? "/" + mode : ""}`;
  return (
    <div className="learning-shell" data-theme={theme}>
      <header className="learning-topbar">
        <Link to={`/learn/${listId}`} className="learning-brand">
          CET-4 <span>STUDIO</span>
        </Link>
        <nav aria-label="学习导航">
          <Link to={`/list/${listId}`}>返回当前 List</Link>
          <Link to={`/learn/${listId}`}>学习首页</Link>
          <Link to={`/learn/${listId}/report`}>学习报告</Link>
        </nav>
        <button
          onClick={() => setTheme(theme === "light" ? "dark" : "light")}
          aria-label="切换深浅主题"
        >
          {theme === "light" ? "深色模式" : "浅色模式"}
        </button>
      </header>
      <main className="learning-main">
        <div className="learning-breadcrumb">
          <span>
            {list?.title ?? listId} {selected ? " / " + selected.zh : ""}
          </span>
          {loaded && (
            <div className="learn-actions">
              <button
                disabled={index <= 0}
                onClick={() => navigate(route(loaded.lists[index - 1].id))}
              >
                上一个 List
              </button>
              <label>
                切换 List
                <select
                  value={listId}
                  onChange={(e) => navigate(route(e.target.value))}
                >
                  {loaded.lists.map((row) => (
                    <option key={row.id} value={row.id}>
                      {row.title}
                    </option>
                  ))}
                </select>
              </label>
              <button
                disabled={index >= loaded.lists.length - 1}
                onClick={() => navigate(route(loaded.lists[index + 1].id))}
              >
                下一个 List
              </button>
            </div>
          )}
        </div>
        {mode && (
          <nav className="learning-mode-nav" aria-label="切换学习模式">
            {modes.map((row) => (
              <Link
                key={row.id}
                className={mode === row.id ? "selected" : ""}
                to={`/learn/${listId}/${row.id}`}
              >
                {row.zh}
              </Link>
            ))}
          </nav>
        )}
        {selected && (
          <header className="mode-heading">
            <p>{selected.title}</p>
            <h1>{selected.zh}</h1>
          </header>
        )}
        {error ? (
          <p role="alert">{error}</p>
        ) : !list || !loaded ? (
          <p role="status">正在加载学习内容…</p>
        ) : mode === "" ? (
          <Dashboard list={list} data={loaded.data} />
        ) : mode === "report" ? (
          <LearningReport list={list} lists={loaded.lists} data={loaded.data} />
        ) : mode === "listening" ? (
          <CustomText listId={list.id} mode="listening" words={[...new Set(list.items.map(word => word.word))]} />
        ) : mode === "speaking" ? (
          <Speaking list={list} />
        ) : mode === "roots" ? (
          <CustomText listId={list.id} mode="roots" words={list.items.map(word => word.word)} />
        ) : mode === "dialogue" ? (
          <CustomText listId={list.id} mode="dialogue" words={[...new Set(list.items.map(word => word.word))]} />
        ) : mode === "scenarios" ? (
          <ScenarioLearning list={list} data={loaded.data} />
        ) : mode === "toeic" ? (
          <ToeicPractice list={list} data={loaded.data} />
        ) : (
          <p role="alert">学习模式不存在，请使用上方入口。</p>
        )}
      </main>
    </div>
  );
}
export default function LearningRouter() {
  const { listId = "list01", mode = "" } = useParams();
  return <Workspace key={listId + ":" + mode} listId={listId} mode={mode} />;
}
