const emoji: Record<string, string> = {
  health: "🩺",
  school: "📘",
  science: "🔬",
  speech: "💬",
  time: "⏳",
  number: "🔢",
  water: "💧",
  animal: "🐦",
  plant: "🌿",
  food: "🥣",
  body: "✋",
  feeling: "🙂",
  nature: "⛰️",
  travel: "🚉",
  home: "🏠",
  place: "📍",
  money: "🪙",
  law: "⚖️",
  society: "🗞️",
  person: "👤",
  work: "🗂️",
  motion: "↗",
  art: "🎨",
  object: "📦",
  abstract: "印",
};

function Scene({ vis }: { vis: string }) {
  switch (vis) {
    case "water":
      return (
        <>
          <path d="M16 86c28-18 48-18 70 0s48 18 76 0 42-16 62 0" fill="none" stroke="currentColor" strokeWidth="3" />
          <circle cx="78" cy="58" r="8" fill="currentColor" opacity="0.25" />
          <path d="M40 40h70" stroke="currentColor" strokeWidth="2" opacity="0.45" />
        </>
      );
    case "plant":
      return (
        <>
          <path d="M120 100V48" stroke="currentColor" strokeWidth="3" />
          <path d="M120 70c-24-8-32-24-28-36 20 4 32 16 28 36zM120 58c22-6 34-20 30-34-18 6-30 18-30 34z" fill="currentColor" opacity="0.28" />
        </>
      );
    case "school":
      return (
        <>
          <path d="M48 78V46h144v32" fill="none" stroke="currentColor" strokeWidth="3" />
          <path d="M70 78V58h28v20M142 78V58h28v20" fill="currentColor" opacity="0.2" />
          <path d="M108 78V62h24v16" stroke="currentColor" strokeWidth="2" />
        </>
      );
    case "science":
      return (
        <>
          <path d="M98 36h44l-10 28a22 22 0 1 1-24 0z" fill="currentColor" opacity="0.22" stroke="currentColor" strokeWidth="3" />
          <path d="M92 36h56" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "time":
      return (
        <>
          <circle cx="120" cy="64" r="28" fill="none" stroke="currentColor" strokeWidth="3" />
          <path d="M120 64V46M120 64l12 8" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "home":
      return (
        <>
          <path d="M48 70 120 38l72 32v40H48z" fill="currentColor" opacity="0.18" stroke="currentColor" strokeWidth="3" />
          <path d="M108 110V82h24v28" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "place":
      return (
        <>
          <path d="M120 34c-16 0-28 12-28 28 0 22 28 42 28 42s28-20 28-42c0-16-12-28-28-28z" fill="currentColor" opacity="0.2" stroke="currentColor" strokeWidth="3" />
          <circle cx="120" cy="62" r="6" fill="currentColor" />
        </>
      );
    case "travel":
      return (
        <>
          <rect x="46" y="58" width="148" height="28" rx="6" fill="currentColor" opacity="0.18" stroke="currentColor" strokeWidth="3" />
          <circle cx="84" cy="96" r="8" fill="none" stroke="currentColor" strokeWidth="3" />
          <circle cx="164" cy="96" r="8" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "person":
      return (
        <>
          <circle cx="120" cy="46" r="14" fill="currentColor" opacity="0.25" stroke="currentColor" strokeWidth="3" />
          <path d="M86 104c6-22 18-32 34-32s28 10 34 32" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "work":
      return (
        <>
          <rect x="54" y="48" width="132" height="58" rx="6" fill="currentColor" opacity="0.16" stroke="currentColor" strokeWidth="3" />
          <path d="M96 48v-8h48v8" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "money":
      return (
        <>
          <circle cx="120" cy="66" r="28" fill="currentColor" opacity="0.16" stroke="currentColor" strokeWidth="3" />
          <path d="M120 50v32M110 58h14a8 8 0 0 1 0 16h-12" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "health":
      return (
        <>
          <rect x="92" y="36" width="56" height="64" rx="8" fill="currentColor" opacity="0.16" stroke="currentColor" strokeWidth="3" />
          <path d="M120 50v28M106 64h28" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "speech":
      return (
        <>
          <path d="M58 42h90v40H86l-20 16v-16H58z" fill="currentColor" opacity="0.16" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "nature":
      return (
        <>
          <path d="M28 96 78 52l28 28 36-44 70 60" fill="none" stroke="currentColor" strokeWidth="3" />
          <circle cx="168" cy="40" r="8" fill="currentColor" opacity="0.35" />
        </>
      );
    case "motion":
      return (
        <>
          <path d="M36 96c32-10 48-46 78-46 22 0 30 18 52 8" fill="none" stroke="currentColor" strokeWidth="3" />
          <path d="M168 50l20 8-18 6" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "animal":
      return (
        <>
          <path d="M70 78c10-28 90-28 100 0" fill="currentColor" opacity="0.18" stroke="currentColor" strokeWidth="3" />
          <circle cx="96" cy="70" r="3" fill="currentColor" />
          <path d="M150 62l16-14M158 74l18-4" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "food":
      return (
        <>
          <path d="M62 70h116v10a30 30 0 0 1-116 0z" fill="currentColor" opacity="0.18" stroke="currentColor" strokeWidth="3" />
          <path d="M92 70c0-16 8-26 14-26s14 10 14 26" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "body":
      return (
        <>
          <path d="M70 78c8-8 22-18 50-18 20 0 40 8 50 22" fill="none" stroke="currentColor" strokeWidth="3" />
          <circle cx="86" cy="62" r="8" fill="currentColor" opacity="0.25" />
        </>
      );
    case "feeling":
      return (
        <>
          <circle cx="120" cy="66" r="30" fill="currentColor" opacity="0.14" stroke="currentColor" strokeWidth="3" />
          <path d="M104 62h6M130 62h6M104 78c8 8 24 8 32 0" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "number":
      return (
        <>
          <path d="M48 96V40M78 96V58M108 96V48M138 96V68M168 96V36M198 96V62" stroke="currentColor" strokeWidth="8" />
        </>
      );
    case "law":
      return (
        <>
          <path d="M120 36v64M78 48h84" stroke="currentColor" strokeWidth="3" />
          <path d="M78 48 62 78h32zM162 48l-16 30h32z" fill="currentColor" opacity="0.2" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "society":
      return (
        <>
          <circle cx="86" cy="64" r="16" fill="currentColor" opacity="0.2" stroke="currentColor" strokeWidth="3" />
          <circle cx="128" cy="56" r="16" fill="currentColor" opacity="0.12" stroke="currentColor" strokeWidth="3" />
          <circle cx="162" cy="70" r="14" fill="currentColor" opacity="0.2" stroke="currentColor" strokeWidth="3" />
        </>
      );
    case "art":
      return (
        <>
          <rect x="64" y="36" width="112" height="72" rx="4" fill="none" stroke="currentColor" strokeWidth="3" />
          <path d="M64 84c22-16 36-4 54-12 16 10 28 6 58-16" fill="currentColor" opacity="0.2" />
        </>
      );
    case "object":
      return (
        <>
          <path d="M70 58h100l-14 40H84z" fill="currentColor" opacity="0.18" stroke="currentColor" strokeWidth="3" />
          <path d="M90 58 102 40h36l12 18" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
    default:
      return (
        <>
          <rect x="78" y="34" width="84" height="68" rx="6" fill="currentColor" opacity="0.12" stroke="currentColor" strokeWidth="3" />
          <circle cx="120" cy="68" r="16" fill="none" stroke="currentColor" strokeWidth="3" />
        </>
      );
  }
}

export function MeaningVisual({ vis, label }: { vis: string; label: string }) {
  const mark = emoji[vis] ?? "印";
  return (
    <figure className="overflow-hidden rounded-2xl bg-muted/80">
      <svg viewBox="0 0 240 128" className="h-32 w-full text-primary sm:h-36" role="img" aria-label={`表示「${label}」的简图`}>
        <Scene vis={vis} />
      </svg>
      <figcaption className="flex items-center gap-2 px-4 pb-3 text-sm text-muted-foreground">
        <span className="grid size-7 place-items-center rounded-full bg-background text-base" aria-hidden>
          {mark}
        </span>
        <span>
          核心意思 · <span className="text-foreground">{label}</span>
        </span>
      </figcaption>
    </figure>
  );
}
