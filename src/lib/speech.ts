export type Accent = "en-GB" | "en-US";

function norm(lang: string) {
  return lang.replace("_", "-").toLowerCase();
}

export function englishVoiceReady() {
  if (typeof window === "undefined" || !window.speechSynthesis) return false;
  const synth = window.speechSynthesis;
  const voices = synth.getVoices();
  if (voices.length === 0) return true;
  return voices.some((voice) => norm(voice.lang).startsWith("en"));
}

export function speak(text: string, lang: Accent) {
  const synth = window.speechSynthesis;
  if (!synth) throw new Error("这台浏览器没有语音朗读。");
  synth.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = lang;
  utterance.rate = 0.92;
  const voices = synth.getVoices();
  const target = lang.toLowerCase();
  const exact = voices.find((voice) => norm(voice.lang) === target);
  const regional = voices.find((voice) => norm(voice.lang).startsWith(target.slice(0, 5)));
  const english = voices.find((voice) => norm(voice.lang).startsWith("en"));
  const picked = exact || regional || english;
  if (picked) utterance.voice = picked;
  synth.speak(utterance);
}
