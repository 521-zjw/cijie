import { WordCard } from "@/components/WordCard";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { useLexicon } from "@/lib/data";
import { loadWord, stageQueue, type Word } from "@/lib/lexicon";
import { knownSet, rateWord, setCursor, useProgress } from "@/lib/progress";
import { stageById } from "@/lib/stages";
import { useEffect, useMemo, useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";

export function StudyPage() {
  const params = useParams();
  const [search] = useSearchParams();
  const stageId = Number(params.id);
  const stage = stageById(stageId);
  const listenOnly = search.get("listen") === "1";
  const { index, keys, status } = useLexicon();
  const progress = useProgress();
  const known = useMemo(() => knownSet(progress), [progress]);
  const [showKnown, setShowKnown] = useState(false);
  const [word, setWord] = useState<Word | null>(null);
  const [error, setError] = useState("");

  const queue = useMemo(
    () => stageQueue(index, stageId, { listenOnly, showKnown, known }),
    [index, stageId, listenOnly, showKnown, known],
  );
  const cursor = progress.cursor[String(stageId)];
  const finished = cursor === "__done__";
  const position = finished ? -1 : Math.max(0, queue.findIndex((row) => row.w === cursor));
  const current = position >= 0 ? queue[position] : undefined;

  useEffect(() => {
    if (!current) {
      setWord(null);
      return;
    }
    let cancelled = false;
    setError("");
    loadWord(current.w, current.c)
      .then((next) => {
        if (!cancelled) setWord(next);
      })
      .catch((reason: unknown) => {
        if (!cancelled) setError(reason instanceof Error ? reason.message : "这个词没有载入");
      });
    const upcoming = queue[position + 1];
    if (upcoming) loadWord(upcoming.w, upcoming.c).catch(() => undefined);
    return () => {
      cancelled = true;
    };
  }, [current, position, queue]);

  useEffect(() => {
    function onKey(event: KeyboardEvent) {
      if (!current) return;
      const target = event.target as HTMLElement | null;
      if (target && ["INPUT", "TEXTAREA"].includes(target.tagName)) return;
      if (event.key === "1") rate(0);
      if (event.key === "2") rate(1);
      if (event.key === "3") rate(2);
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  });

  function rate(score: 0 | 1 | 2) {
    if (!current) return;
    const next = queue[position + 1];
    rateWord(current.w, score);
    setCursor(stageId, next ? next.w : "__done__");
  }

  if (!stage) return <p className="mx-auto max-w-3xl px-4 py-16">没有这个阶段。</p>;
  if (status !== "ready") return <p className="mx-auto max-w-3xl px-4 py-16 text-muted-foreground">正在准备词表…</p>;

  const learned = index.filter((row) => (row.p === stageId || (row.lv ?? 0) === stageId) && known.has(row.w)).length;
  const total = index.filter((row) => row.p === stageId || (row.lv ?? 0) === stageId).length;

  return (
    <main className="mx-auto max-w-3xl px-4 py-5 pb-36">
      <div className="mb-4 flex items-center justify-between gap-3 text-sm">
        <Link to={`/stage/${stage.id}`} className="text-muted-foreground">
          ← {stage.kicker}
        </Link>
        <button type="button" className="text-muted-foreground" onClick={() => setShowKnown((value) => !value)}>
          {showKnown ? "隐藏已认识" : "显示已认识"}
        </button>
      </div>
      {stage.id === 1 ? (
        <p className="mb-4 rounded-xl bg-muted px-3 py-2 text-sm leading-relaxed">
          高中 3500 没吃透之前，不推荐刷题。这一页只背词。
        </p>
      ) : (
        <p className="mb-4 text-sm leading-relaxed text-muted-foreground">{stage.advice}</p>
      )}
      <div className="mb-4 space-y-1">
        <Progress value={total ? (learned / total) * 100 : 0} />
        <p className="text-xs text-muted-foreground">
          {listenOnly ? "只看本级听力词。" : "按词频从高到低。"} 已认识 {learned} / {total}
          {queue.length ? ` · 这一列还剩 ${queue.length}` : ""}
        </p>
      </div>

      {error ? <p className="text-sm text-destructive">{error}</p> : null}
      {!current && queue.length === 0 ? (
        <div className="space-y-3 py-10">
          <h1 className="text-2xl font-medium">这一列表里的词都标过认识了。</h1>
          <p className="text-muted-foreground">可以去复习到期的词，或者打开「显示已认识」再过一遍。</p>
          <Button asChild>
            <Link to="/review">去复习</Link>
          </Button>
        </div>
      ) : null}
      {!current && queue.length > 0 ? (
        <div className="space-y-3 py-10">
          <h1 className="text-2xl font-medium">这一遍走到头了。</h1>
          <p className="text-muted-foreground">还有 {queue.length} 个没有标成认识，多半是刚才点了「不认识」或「模糊」。</p>
          <Button onClick={() => setCursor(stageId, queue[0].w)}>从剩下的第一个再背</Button>
        </div>
      ) : null}
      {current && !word ? <p className="py-10 text-muted-foreground">正在打开 {current.d || current.w}…</p> : null}
      {current && word ? <WordCard word={word} lexiconKeys={keys} /> : null}

      {current ? (
        <div className="fixed inset-x-0 bottom-0 z-20 border-t bg-background/95 px-4 py-3 backdrop-blur">
          <div className="mx-auto flex max-w-3xl gap-2">
            <Button type="button" variant="outline" className="h-12 flex-1" onClick={() => rate(0)}>
              不认识
            </Button>
            <Button type="button" variant="secondary" className="h-12 flex-1" onClick={() => rate(1)}>
              模糊
            </Button>
            <Button type="button" className="h-12 flex-1" onClick={() => rate(2)}>
              认识
            </Button>
          </div>
        </div>
      ) : null}
    </main>
  );
}
