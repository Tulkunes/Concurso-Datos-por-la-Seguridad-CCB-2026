import { useI18n } from "@/i18n";
import { useState, useEffect } from "react";
import { Globe } from "lucide-react";

const sections = [
  { id: "home", key: "home" as const },
  { id: "hook", key: "hook" as const },
  { id: "problem", key: "problem" as const },
  { id: "finding", key: "finding" as const },
  { id: "gender", key: "gender" as const },
  { id: "territory", key: "territory" as const },
  { id: "solutions", key: "solutions" as const },
  { id: "technical", key: "technical" as const },
];

export default function Navigation() {
  const { t, toggleLang } = useI18n();
  const [active, setActive] = useState("home");
  const [scrollProgress, setScrollProgress] = useState(0);

  useEffect(() => {
    const handleScroll = () => {
      const scrollTop = window.scrollY;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      setScrollProgress(docHeight > 0 ? scrollTop / docHeight : 0);

      // Determine active section
      for (let i = sections.length - 1; i >= 0; i--) {
        const el = document.getElementById(sections[i].id);
        if (el && el.getBoundingClientRect().top <= window.innerHeight / 3) {
          setActive(sections[i].id);
          break;
        }
      }
    };

    window.addEventListener("scroll", handleScroll, { passive: true });
    handleScroll();
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  return (
    <>
      {/* Progress bar */}
      <div className="fixed top-0 left-0 right-0 h-1 z-50">
        <div
          className="h-full transition-all duration-150"
          style={{
            width: `${scrollProgress * 100}%`,
            background: `linear-gradient(90deg, #C8102E ${Math.min(scrollProgress * 100, 70)}%, #2ECC71)`,
          }}
        />
      </div>

      {/* Dot navigation */}
      <nav
        className="fixed right-4 top-1/2 -translate-y-1/2 z-40 hidden md:flex flex-col gap-3"
        aria-label="Section navigation"
      >
        {sections.map((section) => (
          <a
            key={section.id}
            href={`#${section.id}`}
            className={`group relative flex items-center justify-end`}
            aria-label={t.nav[section.key]}
          >
            <span className="absolute right-6 px-2 py-1 rounded text-xs bg-[#1A1A2E] text-[#EAEAEA] border border-white/10 opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none">
              {t.nav[section.key]}
            </span>
            <span
              className={`block rounded-full transition-all duration-300 ${
                active === section.id
                  ? "w-3 h-3 bg-[#C8102E]"
                  : "w-2 h-2 bg-[#8D99AE]/40 hover:bg-[#8D99AE]/80"
              }`}
            />
          </a>
        ))}
      </nav>

      {/* Language toggle */}
      <button
        onClick={toggleLang}
        className="fixed top-4 right-4 z-50 flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-[#1A1A2E]/80 backdrop-blur border border-white/10 text-sm text-[#EAEAEA] hover:border-white/30 transition-colors"
        aria-label="Toggle language"
      >
        <Globe className="w-3.5 h-3.5" />
        {t.nav.language}
      </button>
    </>
  );
}
