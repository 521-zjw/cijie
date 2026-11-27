import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { useLexicon } from "@/lib/data";
import { inStage, showWord, type IndexRow } from "@/lib/lexicon";
import { knownSet, useProgress } from "@/lib/progress";
import { stageById } from "@/lib/stages";
import { useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";

const PAGE = 40;

export function BrowsePage() {
  const params = useParams();
  const stageId = Number(params.id);
  const stage = stageById(stageId);
  const { index, status } = useLexicon();
  const progress = useProgress();
  const known = useMemo(() => knownSet(progress), [progress]);
  const [query, setQuery] = useState("");
  const [page, setPage] = useState(0);
  const [listenOnly, setListenOnly] = useState(false);

  const rows = useMemo(() => {
    const q = query.trim().toLowerCase();
    return index
      .filter((row) => inStage(row, stageId))
      .filter((row) => !listenOnly || (row.lv ?? 0) === stageId)
      .filter((row) => !q || row.w.includes(q) || (row.d ?? "").toLowerCase().includes(q) || row.z.includes(query.trim()))
      .sort((a, b) => a.f - b.f || a.w.localeCompare(b.w));
  }, [index, stageId, query, listenOnly]);

  if (!stage) return <p className="mx-auto max-w-3xl px-4 py-16">没有这个阶段。</p>;
  if (status !== "ready") return <p className="mx-auto max-w-3xl px-4 py-16 text-muted-foreground">正在打开列表…</p>;

  const pages = Math.max(1, Math.ceil(rows.length / PAGE));
  const safePage = Math.min(page, pages - 1);
  const slice = rows.slice(safePage * PAGE, safePage * PAGE + PAGE);

  return (
    <main className="mx-auto max-w-3xl space-y-4 px-4 py-6 pb-16">
      <Link to={`/stage/${stage.id}`} className="text-sm text-muted-foreground">
        ← {stage.title}
      </Link>
      <h1 className="font-[family-name:var(--font-word)] text-3xl font-semibold">浏览 {stage.title}</h1>
      <div className="flex gap-2">
        <Input
          id="stage-filter"
          name="q"
          value={query}
          placeholder="在本阶段里筛选"
          aria-label="筛选本阶段"
          className="h-11"
          onChange={(event) => {
            setQuery(event.target.value);
            setPage(0);
          }}
        />
        <Button
          type="button"
          variant={listenOnly ? "default" : "outline"}
          className="h-11 shrink-0"
          onClick={() => {
            setListenOnly((value) => !value);
            setPage(0);
          }}
        >
          听力词
        </Button>
      </div>
      <p className="text-sm text-muted-foreground">{rows.length.toLocaleString("zh-CN")} 个词</p>
      {slice.length === 0 ? <p>没有符合的词。</p> : <WordList rows={slice} known={known} />}
      <div className="flex items-center justify-between">
        <Button type="button" variant="outline" disabled={safePage === 0} onClick={() => setPage(safePage - 1)}>
          上一页
        </Button>
        <span className="text-sm text-muted-foreground">
          {safePage + 1} / {pages}
        </span>
        <Button type="button" variant="outline" disabled={safePage >= pages - 1} onClick={() => setPage(safePage + 1)}>
          下一页
        </Button>
      </div>
    </main>
  );
}

export function WordList({ rows, known }: { rows: IndexRow[]; known: Set<string> }) {
  return (
    <ul className="divide-y overflow-hidden rounded-xl border">
      {rows.map((row) => (
        <li key={row.w}>
          <Link to={`/word/${encodeURIComponent(row.w)}`} className="flex items-baseline justify-between gap-3 px-3 py-3 hover:bg-muted/60">
            <span>
              <span className="font-[family-name:var(--font-word)] text-lg">{showWord(row)}</span>
              <span className="ml-2 text-sm text-muted-foreground">{row.z}</span>
            </span>
            <span className="flex shrink-0 items-center gap-1">
              {known.has(row.w) ? <Badge variant="secondary">已认识</Badge> : null}
              {row.lv ? <Badge variant="outline">听</Badge> : null}
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
