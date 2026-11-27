import { Button } from "@/components/ui/button";
import { setTheme, useProgress } from "@/lib/progress";
import { useEffect } from "react";
import { Link, Outlet, useLocation } from "react-router-dom";

export function Layout() {
  const progress = useProgress();
  const location = useLocation();

  useEffect(() => {
    document.documentElement.classList.toggle("dark", progress.theme === "dark");
  }, [progress.theme]);

  useEffect(() => {
    window.scrollTo(0, 0);
  }, [location.pathname, location.search]);

  return (
    <div className="min-h-svh bg-background text-foreground">
      <header className="sticky top-0 z-20 border-b bg-background/90 backdrop-blur">
        <div className="mx-auto flex max-w-3xl items-center gap-2 px-4 py-3">
          <Link to="/" className="font-[family-name:var(--font-word)] text-xl font-semibold tracking-tight">
            词阶
          </Link>
          <span className="hidden text-sm text-muted-foreground sm:inline">听力阅读 · 五阶段</span>
          <div className="ml-auto flex items-center gap-1">
            <Button variant="ghost" asChild>
              <Link to="/review">复习</Link>
            </Button>
            <Button variant="ghost" asChild>
              <Link to="/about">说明</Link>
            </Button>
            <Button
              variant="outline"
              size="sm"
              onClick={() => setTheme(progress.theme === "dark" ? "light" : "dark")}
            >
              {progress.theme === "dark" ? "日间" : "夜间"}
            </Button>
          </div>
        </div>
      </header>
      <Outlet />
    </div>
  );
}
