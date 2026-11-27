import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { useLexicon } from "@/lib/data";
import { inStage } from "@/lib/lexicon";
import { knownSet, useProgress } from "@/lib/progress";
import { stageById } from "@/lib/stages";
import { useMemo } from "react";
import { Link, useParams } from "react-router-dom";

export function StagePage() {
  const params = useParams();
  const stageId = Number(params.id);
  const stage = stageById(stageId);
  const { index, status } = useLexicon();
  const progress = useProgress();
  const known = useMemo(() => knownSet(progress), [progress]);

  const stats = useMemo(() => {
    if (!stage) return null;
    const rows = index.filter((row) => inStage(row, stage.id));
    const learned = rows.filter((row) => known.has(row.w)).length;
    const fresh = rows.filter((row) => row.p === stage.id).length;
    const listen = rows.filter((row) => (row.lv ?? 0) === stage.id).length;
    const coreLearned = index.filter((row) => row.g & 1 && known.has(row.w)).length;
    const coreTotal = index.filter((row) => row.g & 1).length;
    return { total: rows.length, learned, fresh, listen, coreLearned, coreTotal };
  }, [index, known, stage]);

  if (!stage) return <p className="mx-auto max-w-3xl px-4 py-16">没有这个阶段。</p>;
  if (status !== "ready" || !stats) return <p className="mx-auto max-w-3xl px-4 py-16 text-muted-foreground">正在统计这个阶段…</p>;

  const early = stage.id > 1 && stats.coreTotal > 0 && stats.coreLearned / stats.coreTotal < 0.5;

  return (
    <main className="mx-auto max-w-3xl space-y-5 px-4 py-6 pb-16">
      <Link to="/" className="text-sm text-muted-foreground">
        ← 五个阶段
      </Link>
      <header className="space-y-2">
        <p className="text-sm text-muted-foreground">{stage.kicker}</p>
        <h1 className="font-[family-name:var(--font-word)] text-4xl font-semibold">{stage.title}</h1>
        <Badge variant="outline">{stage.band}</Badge>
      </header>
      <Card className={stage.id === 1 ? "ring-primary/40" : ""}>
        <CardContent className="space-y-2">
          <p className="text-lg leading-relaxed">{stage.advice}</p>
          <p className="text-sm leading-relaxed text-muted-foreground">{stage.detail}</p>
        </CardContent>
      </Card>
      {early ? (
        <p className="rounded-xl bg-muted px-3 py-2 text-sm leading-relaxed">
          高中核心目前认识了 {stats.coreLearned} / {stats.coreTotal}。没吃透之前，不推荐刷题，也不必急着把后面的词表当主线。
        </p>
      ) : null}
      <div className="space-y-2">
        <Progress value={stats.total ? (stats.learned / stats.total) * 100 : 0} />
        <p className="text-sm text-muted-foreground">
          本阶段词表 {stats.total.toLocaleString("zh-CN")}，已认识 {stats.learned.toLocaleString("zh-CN")}。
          其中第一次在本阶段作为主词出现的有 {stats.fresh.toLocaleString("zh-CN")}，本级听力答案词 {stats.listen}。
        </p>
      </div>
      <div className="flex flex-col gap-2 sm:flex-row">
        <Button asChild className="h-11">
          <Link to={`/study/${stage.id}`}>开始背词</Link>
        </Button>
        <Button asChild variant="outline" className="h-11">
          <Link to={`/study/${stage.id}?listen=1`}>只背本级听力词</Link>
        </Button>
        <Button asChild variant="ghost" className="h-11">
          <Link to={`/browse/${stage.id}`}>浏览列表</Link>
        </Button>
      </div>
    </main>
  );
}
