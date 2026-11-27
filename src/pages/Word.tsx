import { WordCard } from "@/components/WordCard";
import { Button } from "@/components/ui/button";
import { useLexicon } from "@/lib/data";
import { loadWord, type Word } from "@/lib/lexicon";
import { rateWord } from "@/lib/progress";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

export function WordPage() {
  const params = useParams();
  const key = decodeURIComponent(params.w ?? "").toLowerCase();
  const { index, keys, status } = useLexicon();
  const [word, setWord] = useState<Word | null>(null);
  const [error, setError] = useState("");
  const row = index.find((item) => item.w === key);

  useEffect(() => {
    if (!row) return;
    let cancelled = false;
    loadWord(row.w, row.c)
      .then((next) => {
        if (!cancelled) setWord(next);
      })
      .catch((reason: unknown) => {
        if (!cancelled) setError(reason instanceof Error ? reason.message : "无法打开");
      });
    return () => {
      cancelled = true;
    };
  }, [row]);

  return (
    <main className="mx-auto max-w-3xl space-y-4 px-4 py-6 pb-16">
      <Link to={row ? `/stage/${row.p}` : "/"} className="text-sm text-muted-foreground">
        ← 返回
      </Link>
      {status === "loading" ? <p className="text-muted-foreground">正在查这个词…</p> : null}
      {status === "ready" && !row ? <p>词库里没有 {key}。</p> : null}
      {error ? <p className="text-sm text-destructive">{error}</p> : null}
      {word ? (
        <>
          <WordCard word={word} lexiconKeys={keys} />
          <div className="flex flex-col gap-2 sm:flex-row">
            <Button type="button" variant="outline" onClick={() => rateWord(word.w, 0)}>
              标为不认识
            </Button>
            <Button type="button" variant="secondary" onClick={() => rateWord(word.w, 1)}>
              标为模糊
            </Button>
            <Button type="button" onClick={() => rateWord(word.w, 2)}>
              标为认识
            </Button>
            <Button asChild variant="ghost">
              <Link to={`/study/${word.p}`}>去这个阶段接着背</Link>
            </Button>
          </div>
        </>
      ) : null}
    </main>
  );
}
