import { useSyncExternalStore } from "react";

export type CardState = { s: 0 | 1 | 2; due: number; iv: number };

export type Store = {
  cards: Record<string, CardState>;
  book: string[];
  cursor: Record<string, string>;
  accent: "en-GB" | "en-US";
  theme: "light" | "dark";
  today: { date: string; n: number };
  lastStage: number;
};

const KEY = "cijie.v1";

const empty = (): Store => ({
  cards: {},
  book: [],
  cursor: {},
  accent: "en-US",
  theme: "light",
  today: { date: "", n: 0 },
  lastStage: 1,
});

function load(): Store {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return empty();
    const parsed = JSON.parse(raw) as Partial<Store>;
    return { ...empty(), ...parsed, cards: parsed.cards ?? {}, book: parsed.book ?? [], cursor: parsed.cursor ?? {} };
  } catch {
    return empty();
  }
}

let state = load();
const listeners = new Set<() => void>();

function emit(next: Store) {
  state = next;
  localStorage.setItem(KEY, JSON.stringify(state));
  listeners.forEach((listener) => listener());
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function snapshot() {
  return state;
}

export function useProgress() {
  return useSyncExternalStore(subscribe, snapshot, snapshot);
}

function todayOf(store: Store): Store["today"] {
  const date = new Date().toISOString().slice(0, 10);
  if (store.today.date === date) return { date, n: store.today.n + 1 };
  return { date, n: 1 };
}

export function rateWord(word: string, score: 0 | 1 | 2) {
  const prev = state.cards[word];
  const now = Date.now();
  const day = 86400000;
  let next: CardState;
  if (score === 0) next = { s: 0, due: now, iv: 0 };
  else if (score === 1) next = { s: 1, due: now + day, iv: 1 };
  else {
    const iv = Math.max(3, (prev?.iv || 1) * 2);
    next = { s: 2, due: now + iv * day, iv };
  }
  emit({ ...state, cards: { ...state.cards, [word]: next }, today: todayOf(state) });
}

export function setCursor(stage: number, word: string) {
  emit({ ...state, lastStage: stage, cursor: { ...state.cursor, [String(stage)]: word } });
}

export function toggleBook(word: string) {
  const has = state.book.includes(word);
  const book = has ? state.book.filter((item) => item !== word) : [word, ...state.book].slice(0, 2000);
  emit({ ...state, book });
}

export function setAccent(accent: Store["accent"]) {
  emit({ ...state, accent });
}

export function setTheme(theme: Store["theme"]) {
  emit({ ...state, theme });
}

export function knownSet(store: Store) {
  const set = new Set<string>();
  for (const [word, card] of Object.entries(store.cards)) {
    if (card.s === 2) set.add(word);
  }
  return set;
}
