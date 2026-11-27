import { useLexicon } from "@/lib/data";
import { STAGES } from "@/lib/stages";
import { Link } from "react-router-dom";

export function AboutPage() {
  const { manifest, status } = useLexicon();
  return (
    <main className="mx-auto max-w-3xl space-y-6 px-4 py-6 pb-16 text-[15px] leading-relaxed">
      <h1 className="font-[family-name:var(--font-word)] text-4xl font-semibold">词阶是怎么收词的</h1>
      <p>
        这是一个离线可用的静态词汇站，对着五阶段计划来背：高中核心、AWL、学术进阶、四级水平、高阶扩展。
        进度存在浏览器本地，没有账号。
      </p>
      {status === "ready" && manifest ? (
        <p>
          当前词库 <strong>{manifest.unique.toLocaleString("zh-CN")}</strong> 个不重复英语词头。
          其中 {manifest.ipaDict.toLocaleString("zh-CN")} 个有 ipa-dict 的国际音标，
          {manifest.withSynonyms.toLocaleString("zh-CN")} 个有 WordNet 同义词，
          {manifest.withAntonyms.toLocaleString("zh-CN")} 个有反义词。
          听力标签 {manifest.listeningTagged.toLocaleString("zh-CN")} 个。
        </p>
      ) : (
        <p className="text-muted-foreground">词数会在词库载入后显示在这里。</p>
      )}
      <section className="space-y-3">
        <h2 className="text-xl font-medium">五个阶段</h2>
        <ol className="space-y-3">
          {STAGES.map((stage) => (
            <li key={stage.id}>
              <Link to={`/stage/${stage.id}`} className="font-medium underline decoration-border underline-offset-4">
                {stage.kicker} · {stage.title}
              </Link>
              <p className="text-muted-foreground">{stage.advice}</p>
            </li>
          ))}
        </ol>
        <p>第一阶段写在最前面：高中 3500 没吃透之前，不推荐刷题。</p>
      </section>
      <section className="space-y-2">
        <h2 className="text-xl font-medium">卡片上的每一项</h2>
        <p>中文意思来自 ECDICT，不另编释义。英式和美式朗读使用浏览器的 Web Speech API，不需要密钥。</p>
        <p>国际音标优先用 ipa-dict 的英式、美式条目。对不上时，如果 ECDICT 有音标，会标明是词典音标。</p>
        <p>五个例句是本项目按词性和学术场景写的原创句，不是剑桥雅思、王陆语料库或其他真题。</p>
        <p>同义词和反义词来自 WordNet。没有就写暂无。</p>
        <p>词根词缀没有可靠开放词源时写暂无，不编造。象形记忆是画面提示，卡片上写明了它不是词源。</p>
      </section>
      <section className="space-y-2">
        <h2 className="text-xl font-medium">版权边界</h2>
        <p>
          不收录官方考试句子，不收录王陆语料库，也不把商业 538 或四级教材词表原文搬进来。
          阶段三、阶段四用的是公开词典标签，当作水平的替代，不是那些书的翻印。
        </p>
        <p>
          来源说明在数据文件{" "}
          <a className="underline decoration-border underline-offset-4" href={`${import.meta.env.BASE_URL}data/NOTICES.txt`}>
            NOTICES.txt
          </a>
          ，重建步骤写在仓库的 README。
        </p>
      </section>
    </main>
  );
}
