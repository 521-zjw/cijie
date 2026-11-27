import { Input } from "@/components/ui/input";
import { WordList } from "@/pages/Browse";
import { useLexicon } from "@/lib/data";
import { knownSet, useProgress } from "@/lib/progress";
import { useMemo } from "react";
import { useSearchParams } from "react-router-dom";

export function SearchPage() {
  const [params, setParams] = useSearchParams();
  const query = params.get("q") ?? "";
  const { index, status } = useLexicon();
  const progress = useProgress();
  const known = useMemo(() => knownSet(progress), [progress]);
  const q = query.trim().toLowerCase();
  const rows = useMemo(() => {
    if (!q) return [];
    return index
      .filter((row) => row.w.includes(q) || (row.d ?? "").toLowerCase().includes(q) || row.z.includes(query.trim()))
      .sort((a, b) => {
        const aStart = a.w.startsWith(q) ? 0 : 1;
        const bStart = b.w.startsWith(q) ? 0 : 1;
        return aStart - bStart || a.f - b.f;
      })
      .slice(0, 60);
  }, [index, q, query]);

  return (
    <main className="mx-auto max-w-3xl space-y-4 px-4 py-6 pb-16">
      <h1 className="font-[family-name:var(--font-word)] text-3xl font-semibold">搜索</h1>
      <Input
        id="lexicon-search"
        name="q"
        value={query}
        autoFocus
        aria-label="搜索单词"
        placeholder="英文或中文"
        className="h-11 text-base"
        onChange={(event) => setParams(event.target.value ? { q: event.target.value } : {}, { replace: true })}
      />
      {status !== "ready" ? <p className="text-muted-foreground">词库还在载入。</p> : null}
      {status === "ready" && !q ? <p className="text-muted-foreground">输入单词或中文意思。做题遇见的生词也可以从这里加入复盘。</p> : null}
      {status === "ready" && q && rows.length === 0 ? <p>词库里没有「{query.trim()}」。</p> : null}
      {rows.length > 0 ? <WordList rows={rows} known={known} /> : null}
    </main>
  );
}
