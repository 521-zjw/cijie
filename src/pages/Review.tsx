import { WordCard } from "@/components/WordCard";
import { Button } from "@/components/ui/button";
import { useLexicon } from "@/lib/data";
import { loadWord, type IndexRow, type Word } from "@/lib/lexicon";
import { rateWord, useProgress } from "@/lib/progress";
import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";

export function ReviewPage() {
  const { index, keys, status } = useLexicon();
  const progress = useProgress();
  const [cursor, setCursor] = useState(0);
  const [word, setWord] = useState<Word | null>(null);
  const [error, setError] = useState("");

  const queue = useMemo(() => {
    const now = Date.now();
    const book = new Set(progress.book);
    return index
      .filter((row) => {
        const card = progress.cards[row.w];
        if (book.has(row.w) && card?.s !== 2) return true;
        if (card && card.s !== 2 && card.due <= now) return true;
        return false;
      })
      .sort((a, b) => (progress.cards[a.w]?.due ?? 0) - (progress.cards[b.w]?.due ?? 0));
  }, [index, progress]);

  const current: IndexRow | undefined = queue[cursor];

  useEffect(() => {
    if (!current) {
      setWord(null);
      return;
    }
    let cancelled = false;
    loadWord(current.w, current.c)
      .then((next) => {
        if (!cancelled) setWord(next);
      })
      .catch((reason: unknown) => {
        if (!cancelled) setError(reason instanceof Error ? reason.message : "无法打开这个词");
      });
    return () => {
      cancelled = true;
    };
  }, [current]);

  function rate(score: 0 | 1 | 2) {
    if (!current) return;
    rateWord(current.w, score);
    setCursor(0);
  }

  return (
    <main className="mx-auto max-w-3xl px-4 py-6 pb-36">
      <h1 className="font-[family-name:var(--font-word)] text-3xl font-semibold">复习与复盘</h1>
      <p className="mt-2 mb-5 text-sm leading-relaxed text-muted-foreground">
        这里是到期的「不认识 / 模糊」，加上你做题后手动加入的生词。不提供套题。
      </p>
      {status !== "ready" ? <p className="text-muted-foreground">词库还在载入。</p> : null}
      {status === "ready" && queue.length === 0 ? (
        <div className="space-y-3">
          <p>现在没有到期的词。</p>
          <Button asChild>
            <Link to="/stage/1">回到第一阶段</Link>
          </Button>
        </div>
      ) : null}
      {error ? <p className="text-sm text-destructive">{error}</p> : null}
      {current && word ? (
        <>
          <p className="mb-3 text-sm text-muted-foreground">还剩 {queue.length} 个</p>
          <WordCard word={word} lexiconKeys={keys} />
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
        </>
      ) : null}
    </main>
  );
}
