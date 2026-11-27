# 词阶

按听力阅读五阶段背单词的静态网站。界面是中文。进度只存在浏览器本地，没有账号，也没有付费接口。

词库现有 **14043** 个不重复英语词头。

## 五个阶段

计划来自使用者的五阶段安排，站点按这个顺序组织，不另起一套：

1. **听力阅读 5.5–6 · 高中核心。** 高考 / 中考标签里的核心词，和听力答案词一起背。高中 3500 没吃透之前，不推荐刷题。本阶段不提供套题。
2. **6–6.5 · AWL。** Coxhead 学术词表词头，加听力答案词。做题时遇见的生词可以搜索后加入复盘。
3. **6.5–7.5 · 学术进阶。** 商业「538」词表没有公开收录。这里用 ECDICT 的雅思标签中、尚未进入前两阶段的词，作为这一档的公开替代。
4. **7.5–9 · 四级水平。** ECDICT 的四级标签，当作这一水平的公开词表，不是任何四级教材或真题的原文。已经认识的词默认跳过。
5. **绝对王者 · 高阶扩展。** 六级、考研、托福、GRE 等公开标签里还没出现过的词，外加听力答案词。不收录王陆语料库。精听精读的生词可以在站内搜索并加入复盘。

同一个词可以同时带「听力答案词」和某个阶段标签。全站词头按不重复计数。

当前规模：

| 阶段 | 学习列表（含前序重叠与听力） | 本阶段第一次作为主词 | 本级听力词 |
| --- | ---: | ---: | ---: |
| 1 高中核心 | 3702 | 3658 | 381 |
| 2 AWL | 676 | 331 | 124 |
| 3 学术进阶 | 2757 | 2658 | 114 |
| 4 四级水平 | 3813 | 582 | 93 |
| 5 高阶扩展 | 6861 | 6814 | 96 |

阶段一的「高中核心」标记是 3625 个词（高考或中考标签，加上个别必收功能词，例如 an）。

## 词卡上有什么

- 词头和中文释义（ECDICT，不另编词典义）
- 英式 / 美式朗读：浏览器 Web Speech API（`en-GB` / `en-US`），不需要密钥
- 国际音标：能对上 [ipa-dict](https://github.com/open-dict-data/ipa-dict) 时分别给出英式和美式。目前 13601 个词有这份音标。对不上时，若 ECDICT 有音标，会标明是词典音标，不把它叫作严格国际音标
- 五个原创学术例句，每句可以单独朗读。讲座、校园、阅读短文风格。不是剑桥雅思、王陆语料库或其他真题
- 词根词缀：没有可靠的开放词源就写「暂无」，不编造
- 同义词、反义词：WordNet 里该词最常用义项有记录才显示。目前 8261 个词有同义词，1365 个词有反义词，其余是「暂无」
- 象形核心记忆：画面提示，卡片上写明它不是词源、也不是字典释义
- 核心意思的简图：站内 SVG，配一个符号。不外链图片

## 本地运行

需要 Node.js 22 左右。

```bash
npm install
npm run build
python3 -m http.server 4178 --directory dist
```

打开 [http://127.0.0.1:4178](http://127.0.0.1:4178)。

开发时也可以：

```bash
npm run dev
```

词库 JSON 已经放在 `public/data/`，访客和 `npm run build` 都不需要重新生成数据。

## 部署到 GitHub Pages

仓库里有 `.github/workflows/pages.yml`。在仓库的 Settings → Pages 里把 Source 选成 GitHub Actions，推到 `main` 之后工作流会构建 `dist` 并发布。

站点使用相对路径和 hash 路由（地址形如 `/#/stage/1`），项目页和个人页都可以。

也可以在本地 `npm run build` 之后，把 `dist/` 目录里的文件放到 Pages 要发布的分支。

## 重建词库

```bash
python3 scripts/build_lexicon.py
```

脚本只使用 Python 标准库。第一次运行会下载这些公开数据，并缓存在 `data-src/cache/`（该目录不提交）：

- [ECDICT](https://github.com/skywind3000/ECDICT) CSV，MIT
- [ipa-dict](https://github.com/open-dict-data/ipa-dict) 的 `en_UK.txt`、`en_US.txt`，MIT
- Princeton WordNet 3.0 的数据文件（经 NLTK 数据包分发）

本地还读取：

- `data-src/awl_headwords.txt`：Coxhead Academic Word List 的 570 个词头
- `scripts/listening_lexicon.py`：按公开题型（表格、地图、校园、讲座）整理的听力答案词，不是任何真题答案或王陆语料库
- `scripts/handmade_sentences.py`：最高频功能词的原创例句

脚本会检查不重复词头不少于 10000，并且每个词都有中文释义和 5 个包含该词的例句。

## 数据来源与许可

详细声明在 [`public/data/NOTICES.txt`](public/data/NOTICES.txt)，会随站点一起发布。

- 中文释义、词频、考试标签、词形变化：ECDICT，MIT，Copyright Linwei / skywind3000
- 英式 / 美式国际音标：ipa-dict，MIT，Copyright 2016 dohliam
- 同义词和反义词：Princeton WordNet 3.0，Copyright 2006 Princeton University。使用时须保留其版权声明；本站不用 Princeton 的名义做宣传
- AWL 词头：Averil Coxhead 公布的学术词表。Coxhead, A. (2000). A new academic word list. *TESOL Quarterly, 34*(2), 213–238. [官方页面](https://www.wgtn.ac.nz/lals/resources/academicwordlist)

阶段标签的含义：

- 阶段一用 ECDICT 的 `gk`（高考）和 `zk`（中考）标签，作为高中 3500 的公开对应，不是某本教辅的扫描件
- 阶段三用 `ielts` 标签中还没进入前两阶段的词，代替商业 538 词书，不是那本书的原文
- 阶段四用 `cet4` 标签，代替四级词表，不收录教材或真题正文
- 阶段五用尚未归入前面阶段的 `cet6`、`ky`、`toefl`、`gre` 标签

## 版权边界

不收录、也不重构剑桥雅思真题句子、王陆语料库或其他版权试卷原文。例句、象形记忆和听力提示都是这个项目写的，只帮助理解词义。词根词缀没有开放数据支撑时写「暂无」。

## 隐私

学习进度、生词本和英/美口音偏好写在 `localStorage` 键 `cijie.v1`。清除站点数据就会重置。没有后端。

已经打开过的词块会放进浏览器的 Cache Storage（`cijie-v1`），便于短暂离线再看。
