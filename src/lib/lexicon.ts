export type Word = {
  w: string;
  d?: string;
  pos: string;
  pl: string;
  uk?: string;
  us?: string;
  ph?: string;
  ik?: "ipa-dict" | "ecdict";
  zh: string;
  z: string;
  p: number;
  core: number;
  awl: number;
  band: number;
  cet4: number;
  lv: number;
  tip: string;
  fq: string;
  ex: string[];
  forms: string;
  root: null | { parts: { f: string; z: string }[]; note?: string };
  syn: string[];
  ant: string[];
  mm: string;
  vis: string;
};

export type IndexRow = {
  w: string;
  d?: string;
  z: string;
  p: number;
  c: number;
  f: number;
  g: number;
  lv?: number;
  pos: string;
};

export type Manifest = {
  name: string;
  unique: number;
  chunks: number;
  built: string;
  stageCounts: Record<string, { queue: number; primary: number; listen: number }>;
  ipaDict: number;
  ecdictPhonetic: number;
  withSynonyms: number;
  withAntonyms: number;
  listeningTagged: number;
};

export function showWord(row: { w: string; d?: string }) {
  return row.d || row.w;
}

export function inStage(row: IndexRow, stage: number) {
  const level = row.lv ?? 0;
  if (row.p === stage || level === stage) return true;
  if (stage === 1 && row.g & 1) return true;
  if (stage === 2 && row.g & 2) return true;
  if (stage === 3 && row.g & 4) return true;
  if (stage === 4 && row.g & 8) return true;
  return false;
}

const chunkCache = new Map<number, Map<string, Word>>();
let indexCache: IndexRow[] | null = null;
let manifestCache: Manifest | null = null;

async function fetchJson<T>(path: string): Promise<T> {
  const url = new URL(path, document.baseURI).href;
  const cache = "caches" in window ? await caches.open("cijie-v1") : null;
  try {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`${response.status} ${path}`);
    if (cache) await cache.put(url, response.clone());
    return (await response.json()) as T;
  } catch (error) {
    if (cache) {
      const hit = await cache.match(url);
      if (hit) return (await hit.json()) as T;
    }
    throw error;
  }
}

export async function loadManifest() {
  if (!manifestCache) manifestCache = await fetchJson<Manifest>("data/manifest.json");
  return manifestCache;
}

export async function loadIndex() {
  if (!indexCache) indexCache = await fetchJson<IndexRow[]>("data/index.json");
  return indexCache;
}

export async function loadWord(key: string, chunk: number) {
  let map = chunkCache.get(chunk);
  if (!map) {
    const list = await fetchJson<Word[]>(`data/chunks/${String(chunk).padStart(3, "0")}.json`);
    map = new Map(list.map((word) => [word.w, word]));
    chunkCache.set(chunk, map);
  }
  const word = map.get(key);
  if (!word) throw new Error(`词条不在词库中：${key}`);
  return word;
}

export function stageQueue(
  index: IndexRow[],
  stage: number,
  options: { listenOnly: boolean; showKnown: boolean; known: Set<string> },
) {
  return index
    .filter((row) => inStage(row, stage))
    .filter((row) => !options.listenOnly || (row.lv ?? 0) === stage)
    .filter((row) => options.showKnown || !options.known.has(row.w))
    .sort((a, b) => a.f - b.f || a.w.localeCompare(b.w));
}
