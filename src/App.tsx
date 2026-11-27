import { Layout } from "@/components/Layout";
import { LexiconProvider } from "@/lib/data";
import { AboutPage } from "@/pages/About";
import { BrowsePage } from "@/pages/Browse";
import { HomePage } from "@/pages/Home";
import { ReviewPage } from "@/pages/Review";
import { SearchPage } from "@/pages/Search";
import { StagePage } from "@/pages/Stage";
import { StudyPage } from "@/pages/Study";
import { WordPage } from "@/pages/Word";
import { HashRouter, Route, Routes } from "react-router-dom";

export default function App() {
  return (
    <LexiconProvider>
      <HashRouter>
        <Routes>
          <Route element={<Layout />}>
            <Route path="/" element={<HomePage />} />
            <Route path="/stage/:id" element={<StagePage />} />
            <Route path="/study/:id" element={<StudyPage />} />
            <Route path="/browse/:id" element={<BrowsePage />} />
            <Route path="/search" element={<SearchPage />} />
            <Route path="/review" element={<ReviewPage />} />
            <Route path="/word/:w" element={<WordPage />} />
            <Route path="/about" element={<AboutPage />} />
          </Route>
        </Routes>
      </HashRouter>
    </LexiconProvider>
  );
}
