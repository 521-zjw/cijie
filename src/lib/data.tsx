import { loadIndex, loadManifest, type IndexRow, type Manifest } from "@/lib/lexicon";
import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";

type Status = "loading" | "ready" | "error";

type LexiconState = {
  status: Status;
  error: string;
  index: IndexRow[];
  manifest: Manifest | null;
  keys: Set<string>;
  reload: () => void;
};

const LexiconContext = createContext<LexiconState | null>(null);

export function LexiconProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState<Status>("loading");
  const [error, setError] = useState("");
  const [index, setIndex] = useState<IndexRow[]>([]);
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const [tick, setTick] = useState(0);

  useEffect(() => {
    let cancelled = false;
    setStatus("loading");
    Promise.all([loadManifest(), loadIndex()])
      .then(([nextManifest, nextIndex]) => {
        if (cancelled) return;
        setManifest(nextManifest);
        setIndex(nextIndex);
        setStatus("ready");
      })
      .catch((reason: unknown) => {
        if (cancelled) return;
        setError(reason instanceof Error ? reason.message : "载入失败");
        setStatus("error");
      });
    return () => {
      cancelled = true;
    };
  }, [tick]);

  const keys = useMemo(() => new Set(index.map((row) => row.w)), [index]);
  const value = useMemo<LexiconState>(
    () => ({
      status,
      error,
      index,
      manifest,
      keys,
      reload: () => setTick((value) => value + 1),
    }),
    [status, error, index, manifest, keys],
  );

  return <LexiconContext.Provider value={value}>{children}</LexiconContext.Provider>;
}

export function useLexicon() {
  const value = useContext(LexiconContext);
  if (!value) throw new Error("useLexicon outside provider");
  return value;
}
