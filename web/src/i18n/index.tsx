import React, { createContext, useContext, useState, useCallback, useEffect } from "react";
import { es, type Translations } from "./es";
import { en } from "./en";

type Lang = "es" | "en";

interface I18nContextType {
  t: Translations;
  lang: Lang;
  toggleLang: () => void;
}

const I18nContext = createContext<I18nContextType>({
  t: es,
  lang: "es",
  toggleLang: () => {},
});

const translations: Record<Lang, Translations> = { es, en };

function getInitialLang(): Lang {
  if (typeof window !== "undefined") {
    try {
      const storedLang = window.localStorage.getItem("lang");
      if (storedLang === "es" || storedLang === "en") {
        return storedLang;
      }
    } catch {
      // Ignorar errores de acceso a localStorage (por ejemplo, en modo privado)
    }
  }

  if (typeof document !== "undefined") {
    const htmlLang = document.documentElement.lang;
    if (htmlLang === "es" || htmlLang === "en") {
      return htmlLang;
    }
  }

  return "es";
}

export function I18nProvider({ children }: { children: React.ReactNode }) {
  const [lang, setLang] = useState<Lang>(() => getInitialLang());

  const toggleLang = useCallback(() => {
    setLang((prev) => (prev === "es" ? "en" : "es"));
  }, []);

  useEffect(() => {
    if (typeof document !== "undefined") {
      document.documentElement.lang = lang;
    }
    if (typeof window !== "undefined") {
      try {
        window.localStorage.setItem("lang", lang);
      } catch {
        // Ignorar errores de acceso a localStorage
      }
    }
  }, [lang]);

  return (
    <I18nContext.Provider value={{ t: translations[lang], lang, toggleLang }}>
      {children}
    </I18nContext.Provider>
  );
}

export function useI18n() {
  return useContext(I18nContext);
}
