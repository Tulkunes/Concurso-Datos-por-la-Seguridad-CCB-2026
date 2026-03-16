import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { ExternalLink, FileText, Database, BookOpen, Code2 } from "lucide-react";

const analysisScripts = [
  { file: "percepcion_victimizacion.py", descKey: "percepcion" as const },
  { file: "cancelacion_empresarial.py", descKey: "cancelacion" as const },
  { file: "dimension_genero.py", descKey: "genero" as const },
  { file: "costo_economico.py", descKey: "costo" as const },
  { file: "figuras_adicionales.py", descKey: "figuras" as const },
];

export default function TechnicalSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);

  return (
    <section
      id="technical"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-5xl mx-auto"
    >
      <div
        className={`text-center mb-16 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section7.title}
        </h2>
        <p className="text-lg text-[#8D99AE]">{t.section7.subtitle}</p>
      </div>

      {/* Stats grid */}
      <div
        className={`grid grid-cols-2 md:grid-cols-4 gap-4 mb-16 transition-all duration-1000 delay-300 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        {[
          { icon: <Database className="w-6 h-6" />, label: t.section7.databases, value: "6" },
          { icon: <FileText className="w-6 h-6" />, label: t.section7.records, value: "421K" },
          { icon: <FileText className="w-6 h-6" />, label: t.section7.visualizations, value: "14" },
          { icon: <BookOpen className="w-6 h-6" />, label: t.section7.insight, value: "1" },
        ].map((stat, idx) => (
          <div
            key={stat.label}
            className="bg-[#1A1A2E]/50 border border-white/10 rounded-xl p-6 text-center"
            style={{ transitionDelay: `${idx * 100}ms` }}
          >
            <div className="text-[#C8102E] mb-2 flex justify-center">{stat.icon}</div>
            <div className="text-3xl font-bold text-[#EAEAEA] mb-1">{stat.value}</div>
            <div className="text-xs text-[#8D99AE]">{stat.label}</div>
          </div>
        ))}
      </div>

      {/* Analysis scripts */}
      <div
        className={`mb-16 transition-all duration-1000 delay-500 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h3 className="text-xl font-bold text-[#EAEAEA] mb-6 flex items-center gap-2">
          <Code2 className="w-5 h-5 text-[#C8102E]" />
          {t.section7.analysisScripts}
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {analysisScripts.map((s) => {
            const desc = t.section7.scriptDescriptions[s.descKey];
            return (
            <div
              key={s.file}
              className="flex items-center gap-3 bg-[#1A1A2E]/30 border border-white/5 rounded-lg p-4 hover:border-white/15 transition-colors"
            >
              <div className="w-10 h-10 rounded-lg bg-[#C8102E]/10 text-[#C8102E] flex items-center justify-center shrink-0">
                <Code2 className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="text-sm font-mono text-[#EAEAEA] truncate">{s.file}</div>
                <div className="text-xs text-[#8D99AE]">{desc}</div>
              </div>
            </div>
            );
          })}
        </div>
      </div>

      {/* Notebook */}
      <div
        className={`mb-16 transition-all duration-1000 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h3 className="text-xl font-bold text-[#EAEAEA] mb-6 flex items-center gap-2">
          <BookOpen className="w-5 h-5 text-[#2ECC71]" />
          {t.section7.notebooks}
        </h3>
        <div
          className="flex items-center gap-3 bg-[#1A1A2E]/30 border border-white/5 rounded-lg p-4"
        >
          <div className="w-10 h-10 rounded-lg bg-[#2ECC71]/10 text-[#2ECC71] flex items-center justify-center shrink-0">
            📓
          </div>
          <div className="flex-1 min-w-0">
            <div className="text-sm font-mono text-[#EAEAEA] truncate">
              analisis_seguridad_empresarial.ipynb
            </div>
            <div className="text-xs text-[#8D99AE]">{t.section7.notebookDescription}</div>
          </div>
        </div>
      </div>

      {/* GitHub link */}
      <div className="text-center">
        <a
          href="https://github.com/Tulkunes/Concurso-Datos-por-la-Seguridad-CCB-2026"
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-[#C8102E] text-white font-semibold hover:bg-[#A00D24] transition-colors"
        >
          <ExternalLink className="w-4 h-4" />
          {t.section7.repoLink}
        </a>
      </div>
    </section>
  );
}
