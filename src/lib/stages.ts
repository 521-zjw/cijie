export const STAGES = [
  {
    id: 1,
    band: "听力阅读 5.5–6",
    title: "高中核心",
    kicker: "第一阶段",
    advice: "高中 3500 和听力答案词一起背。高中 3500 没吃透之前，不推荐刷题。",
    detail:
      "用公开词典里的高考、中考标签收成一份高中核心词表，和听力第一节会写到的答案词一起记。这一阶段的任务是把词认熟，不是刷套题。",
  },
  {
    id: 2,
    band: "听力阅读 6–6.5",
    title: "AWL 学术词",
    kicker: "第二阶段",
    advice: "AWL + 听力答案词 + 做题 / 复盘生词。",
    detail:
      "Academic Word List 是 Coxhead 公布的 570 个学术词族词头。做题时遇见的生词，用搜索加进复盘，不在这里做套题。",
  },
  {
    id: 3,
    band: "听力阅读 6.5–7.5",
    title: "学术进阶",
    kicker: "第三阶段",
    advice: "学术进阶词（538 档的公开替代）+ 听力答案词 + 做题 / 复盘生词。",
    detail:
      "商业「538」词表不公开收录。这里用 ECDICT 雅思标签里、还没在前两阶段出现的词，作为这一档的公开替代。",
  },
  {
    id: 4,
    band: "听力阅读 7.5–9",
    title: "四级水平",
    kicker: "第四阶段",
    advice: "四级词汇 + 听力答案词 + 做题 / 复盘生词。",
    detail:
      "用 ECDICT 的四级标签作为这一水平的公开词表，不收录任何四级教材或真题原文。已经在前面阶段认识的词可以跳过。",
  },
  {
    id: 5,
    band: "绝对王者",
    title: "高阶扩展",
    kicker: "第五阶段",
    advice: "高阶学术词与雅思向扩展 + 听力答案词 + 做题 / 复盘生词。",
    detail:
      "精听精读里遇到的生词可以在这里搜索并加入复盘。词库来自六级、考研、托福、GRE 等公开标签，不收录王陆语料库。",
  },
] as const;

export function stageById(id: number) {
  return STAGES.find((stage) => stage.id === id);
}
