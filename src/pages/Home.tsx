import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Progress } from "@/components/ui/progress";
import { useLexicon } from "@/lib/data";
import { inStage, showWord } from "@/lib/lexicon";
import { knownSet, useProgress } from "@/lib/progress";
import { STAGES } from "@/lib/stages";
import { useMemo, useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export function HomePage() {
  const { index, manifest, status, error, reload } = useLexicon();
  const progress = useProgress();
  const navigate = useNavigate();
  const [query, setQuery] = useState("");
  const known = useMemo(() => knownSet(progress), [progress]);

  const counts = useMemo(() => {
    return STAGES.map((stage) => {
      const rows = index.filter((row) => inStage(row, stage.id));
      const learned = rows.filter((row) => known.has(row.w)).length;
      return { stage, total: rows.length, learned, listen: rows.filter((row) => (row.lv ?? 0) === stage.id).length };
    });
  }, [index, known]);

  const last = counts.find((item) => item.stage.id === progress.lastStage) ?? counts[0];
  const resume = last
    ? index
        .filter((row) => inStage(row, last.stage.id) && !known.has(row.w))
        .sort((a, b) => a.f - b.f)[0]
    : undefined;

  if (status === "loading") return <p className="mx-auto max-w-3xl px-4 py-16 text-muted-foreground">正在打开词库…</p>;
  if (status === "error") {
    return (
      <div className="mx-auto max-w-3xl space-y-3 px-4 py-16">
        <p>词库没有载入。</p>
        <p className="text-sm text-muted-foreground">{error}</p>
        <Button onClick={reload}>重试</Button>
      </div>
    );
  }

  return (
    <main className="mx-auto max-w-3xl space-y-8 px-4 py-6 pb-16">
      <section className="space-y-3">
        <p className="text-sm tracking-wide text-muted-foreground">按截图里的五阶段走</p>
        <h1 className="font-[family-name:var(--font-word)] text-4xl leading-tight font-semibold sm:text-5xl">
          先把词吃透，再谈刷题。
        </h1>
        <p className="max-w-xl text-base leading-relaxed text-muted-foreground">
          词库共 {manifest?.unique.toLocaleString("zh-CN")} 个不重复词头。进度只存在这台设备上。
          {progress.today.n > 0 ? ` 今天看过 ${progress.today.n} 个。` : ""}
        </p>
      </section>

      <Card>
        <CardContent className="space-y-3">
          <p className="text-sm text-muted-foreground">继续学习</p>
          {resume && last ? (
            <>
              <p className="text-lg">
                {last.stage.kicker} · {last.stage.title}
                <span className="mt-1 block text-sm text-muted-foreground">
                  下一个未认识的词是 {showWord(resume)} · {resume.z}
                </span>
              </p>
              <Progress value={last.total ? (last.learned / last.total) * 100 : 0} />
              <p className="text-sm text-muted-foreground">
                已认识 {last.learned} / {last.total}
              </p>
              <Button asChild>
                <Link to={`/study/${last.stage.id}`}>从这里继续</Link>
              </Button>
            </>
          ) : (
            <>
              <p>五个阶段里标过「认识」的词，今天先复习，或者从第一阶段再过一遍。</p>
              <Button asChild>
                <Link to="/review">去复习</Link>
              </Button>
            </>
          )}
        </CardContent>
      </Card>

      <form
        className="flex gap-2"
        onSubmit={(event) => {
          event.preventDefault();
          navigate(`/search?q=${encodeURIComponent(query.trim())}`);
        }}
      >
        <Input
          id="home-search"
          name="q"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="搜英文或中文，例如 library、图书馆"
          aria-label="搜索单词"
          className="h-11 text-base"
        />
        <Button type="submit" className="h-11">
          搜索
        </Button>
      </form>

      <section className="space-y-3">
        <h2 className="text-sm font-medium tracking-wide text-muted-foreground">学习路径</h2>
        <ol className="space-y-3">
          {counts.map(({ stage, total, learned, listen }, index) => (
            <li key={stage.id}>
              <Link to={`/stage/${stage.id}`} className="block">
                <Card className="transition-colors hover:bg-muted/40">
                  <CardContent className="grid grid-cols-[auto_1fr] gap-4">
                    <div className="font-[family-name:var(--font-word)] text-2xl font-semibold text-primary">
                      {String(index + 1).padStart(2, "0")}
                    </div>
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <h3 className="text-lg font-medium">{stage.title}</h3>
                        <Badge variant="outline">{stage.band}</Badge>
                      </div>
                      <p className="text-sm leading-relaxed text-muted-foreground">{stage.advice}</p>
                      <p className="text-sm">
                        词表 {total.toLocaleString("zh-CN")} · 已认识 {learned.toLocaleString("zh-CN")} · 本级听力 {listen}
                      </p>
                    </div>
                  </CardContent>
                </Card>
              </Link>
            </li>
          ))}
        </ol>
      </section>
    </main>
  );
}
