import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { MeaningVisual } from "@/components/Visual";
import type { Word } from "@/lib/lexicon";
import { showWord } from "@/lib/lexicon";
import { setAccent, toggleBook, useProgress } from "@/lib/progress";
import { speak, type Accent } from "@/lib/speech";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

function play(text: string, lang: Accent, setError: (value: string) => void) {
  try {
    speak(text, lang);
    setError("");
  } catch (error) {
    setError(error instanceof Error ? error.message : "无法朗读");
  }
}

export function WordCard({
  word,
  lexiconKeys,
}: {
  word: Word;
  lexiconKeys?: Set<string>;
}) {
  const progress = useProgress();
  const [error, setError] = useState("");
  const [voiceNote, setVoiceNote] = useState("");
  const head = showWord(word);

  useEffect(() => {
    const synth = window.speechSynthesis;
    if (!synth) {
      setVoiceNote("这台浏览器不能朗读。");
      return;
    }
    const check = () => {
      const voices = synth.getVoices();
      if (voices.length > 0 && !voices.some((voice) => voice.lang.toLowerCase().startsWith("en"))) {
        setVoiceNote("这台设备没有英语语音包。按钮仍会调用朗读，换到手机或桌面浏览器通常就能出声。");
      }
    };
    check();
    if (typeof synth.addEventListener !== "function") return;
    synth.addEventListener("voiceschanged", check);
    return () => synth.removeEventListener("voiceschanged", check);
  }, []);
  const saved = progress.book.includes(word.w);
  const accent = progress.accent;

  return (
    <article className="space-y-5">
      <MeaningVisual vis={word.vis} label={word.z} />
      <header className="space-y-3">
        <div className="flex flex-wrap gap-1.5">
          <Badge variant="secondary">阶段 {word.p}</Badge>
          {word.core ? <Badge variant="outline">高中核心</Badge> : null}
          {word.awl ? <Badge variant="outline">AWL</Badge> : null}
          {word.band ? <Badge variant="outline">学术进阶</Badge> : null}
          {word.cet4 ? <Badge variant="outline">四级水平</Badge> : null}
          {word.lv ? <Badge variant="outline">听力答案词 · {word.lv}</Badge> : null}
          <Badge variant="ghost">{word.fq}</Badge>
        </div>
        <div>
          <p className="text-sm text-muted-foreground">{word.pl}</p>
          <h1 className="font-[family-name:var(--font-word)] text-4xl leading-tight font-semibold tracking-tight sm:text-5xl">
            {head}
          </h1>
        </div>
        <IpaLine word={word} />
        <div className="flex flex-wrap gap-2">
          <Button type="button" variant={accent === "en-GB" ? "default" : "outline"} onClick={() => { setAccent("en-GB"); play(head, "en-GB", setError); }}>
            英式发音
          </Button>
          <Button type="button" variant={accent === "en-US" ? "default" : "outline"} onClick={() => { setAccent("en-US"); play(head, "en-US", setError); }}>
            美式发音
          </Button>
          <Button type="button" variant="ghost" onClick={() => toggleBook(word.w)}>
            {saved ? "已在复盘" : "加入复盘"}
          </Button>
        </div>
        {error ? <p className="text-sm text-destructive">{error}</p> : null}
        {voiceNote ? <p className="text-sm text-muted-foreground">{voiceNote}</p> : null}
        <p className="text-lg leading-relaxed">{word.zh}</p>
        {word.forms ? <p className="text-sm text-muted-foreground">词形 · {word.forms}</p> : null}
        {word.tip ? (
          <p className="rounded-xl bg-muted px-3 py-2 text-sm leading-relaxed text-muted-foreground">
            听力提示 · {word.tip}
          </p>
        ) : null}
      </header>

      <section className="space-y-2">
        <div className="flex items-center justify-between gap-3">
          <h2 className="text-sm font-medium tracking-wide text-muted-foreground">原创例句</h2>
          <p className="text-xs text-muted-foreground">口音：{accent === "en-GB" ? "英式" : "美式"}</p>
        </div>
        <ol className="space-y-2">
          {word.ex.map((sentence, index) => (
            <li key={sentence} className="flex gap-2 rounded-xl bg-muted/70 p-3">
              <span className="mt-0.5 text-sm text-muted-foreground">{index + 1}</span>
              <p className="flex-1 text-[15px] leading-relaxed">{sentence}</p>
              <Button
                type="button"
                size="icon"
                variant="outline"
                className="shrink-0"
                aria-label={`朗读第 ${index + 1} 句`}
                onClick={() => play(sentence, accent, setError)}
              >
                ▶
              </Button>
            </li>
          ))}
        </ol>
        <p className="text-xs leading-relaxed text-muted-foreground">例句均为原创学术场景，不是剑桥雅思或任何真题原文。</p>
      </section>

      <section className="space-y-2">
        <h2 className="text-sm font-medium tracking-wide text-muted-foreground">词根词缀</h2>
        {word.root ? (
          <p className="leading-relaxed">
            {word.root.parts.map((part) => `${part.f} ${part.z}`).join(" + ")}
            {word.root.note ? `。${word.root.note}` : ""}
          </p>
        ) : (
          <p className="leading-relaxed text-muted-foreground">暂无。没有可靠的公开词源时，这里不编造。</p>
        )}
      </section>

      <section className="grid gap-3 sm:grid-cols-2">
        <div>
          <h2 className="text-sm font-medium tracking-wide text-muted-foreground">同义词</h2>
          <p className="mt-1 leading-relaxed">
            {word.syn.length ? <Related words={word.syn} lexiconKeys={lexiconKeys} /> : "暂无"}
          </p>
        </div>
        <div>
          <h2 className="text-sm font-medium tracking-wide text-muted-foreground">反义词</h2>
          <p className="mt-1 leading-relaxed">
            {word.ant.length ? <Related words={word.ant} lexiconKeys={lexiconKeys} /> : "暂无"}
          </p>
        </div>
      </section>

      <section className="rounded-2xl border border-dashed p-4">
        <h2 className="text-sm font-medium tracking-wide text-muted-foreground">象形核心记忆</h2>
        <p className="mt-2 leading-relaxed">{word.mm}</p>
      </section>
    </article>
  );
}

function IpaLine({ word }: { word: Word }) {
  if (word.ik === "ipa-dict" && (word.uk || word.us)) {
    return (
      <p className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-muted-foreground">
        {word.uk ? <span>英 /{word.uk}/</span> : <span>英 暂无</span>}
        {word.us ? <span>美 /{word.us}/</span> : <span>美 暂无</span>}
        <span>国际音标 · ipa-dict</span>
      </p>
    );
  }
  if (word.ph) {
    return <p className="text-sm text-muted-foreground">词典音标 /{word.ph}/ · ECDICT，不是严格的英美对照国际音标</p>;
  }
  return <p className="text-sm text-muted-foreground">暂无可靠音标。仍可以用英式 / 美式按钮朗读。</p>;
}

function Related({ words, lexiconKeys }: { words: string[]; lexiconKeys?: Set<string> }) {
  return (
    <>
      {words.map((item, index) => {
        const key = item.toLowerCase();
        const linked = lexiconKeys?.has(key);
        return (
          <span key={item}>
            {index > 0 ? "、" : null}
            {linked ? (
              <Link className="underline decoration-border underline-offset-4" to={`/word/${encodeURIComponent(key)}`}>
                {item}
              </Link>
            ) : (
              item
            )}
          </span>
        );
      })}
    </>
  );
}
