import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { asset, type List, type Manifest } from "../types";
import { loadWords } from "../drafts";
import { modes, type LearningData } from "./types";
import { useLearningProgress } from "./progress";
import { loadLearningData } from "./data";
import { Dashboard, LearningReport } from "./Dashboard";
import { Listening } from "./Listening";
import { Speaking } from "./Speaking";
import { Roots } from "./Roots";
import { DialogueLearning } from "./Dialogue";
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
          <Listening list={list} />
        ) : mode === "speaking" ? (
          <Speaking list={list} />
        ) : mode === "roots" ? (
          <Roots list={list} data={loaded.data} />
        ) : mode === "dialogue" ? (
          <DialogueLearning list={list} data={loaded.data} />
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
