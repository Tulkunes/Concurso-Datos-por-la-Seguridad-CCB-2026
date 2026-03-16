import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { useState } from "react";
import {
  Shield,
  BarChart3,
  Building2,
  Users,
  MapPin,
  Briefcase,
} from "lucide-react";

const icons = [Shield, BarChart3, Building2, Users, MapPin, Briefcase];

export default function SolutionsSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);
  const [expanded, setExpanded] = useState<number | null>(null);
  const flowSteps = t.section6.flowSteps;

  return (
    <section
      id="solutions"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-5xl mx-auto"
    >
      <div
        className={`text-center mb-16 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section6.title}
        </h2>
        <p className="text-lg text-[#8D99AE]">{t.section6.subtitle}</p>
      </div>

      {/* Theory of Change flow */}
      <div
        className={`mb-16 flex flex-wrap justify-center gap-4 transition-all duration-1000 delay-300 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {flowSteps.map((step: string, idx: number) => (
          <div
            key={step}
            className={`px-4 py-2 rounded-lg text-sm font-medium border transition-all duration-500 ${
              idx === 3
                ? "border-[#2ECC71] text-[#2ECC71] bg-[#2ECC71]/10"
                : "border-white/10 text-[#8D99AE] bg-white/5"
            }`}
            style={{ transitionDelay: `${idx * 200 + 400}ms` }}
          >
            {step}
          </div>
        ))}
      </div>

      {/* Recommendation cards */}
      <div className="grid gap-4">
        {t.section6.recs.map((rec, idx) => {
          const Icon = icons[idx];
          const isExpanded = expanded === idx;

          return (
            <div
              key={rec.id}
              className={`rounded-xl border transition-all duration-700 ${
                isExpanded
                  ? "border-[#2ECC71]/40 bg-[#2ECC71]/5"
                  : "border-white/10 bg-[#1A1A2E]/50 hover:border-white/20"
              } ${
                inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-4"
              }`}
              style={{ transitionDelay: `${idx * 100 + 600}ms` }}
            >
              <button
                className="w-full p-6 flex items-center gap-4 text-left"
                onClick={() => setExpanded(isExpanded ? null : idx)}
                aria-expanded={isExpanded}
              >
                <div
                  className={`w-12 h-12 rounded-xl flex items-center justify-center shrink-0 ${
                    isExpanded ? "bg-[#2ECC71]/20 text-[#2ECC71]" : "bg-white/5 text-[#8D99AE]"
                  }`}
                >
                  <Icon className="w-6 h-6" />
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-mono text-[#C8102E] font-bold">
                      {rec.id}
                    </span>
                    <h3 className="text-base font-semibold text-[#EAEAEA] truncate">
                      {rec.name}
                    </h3>
                  </div>
                  <div className="flex flex-wrap gap-3 mt-1 text-xs text-[#8D99AE]">
                    <span>📊 {rec.impact}</span>
                    <span>💰 ROI: {rec.roi}</span>
                  </div>
                </div>

                <svg
                  className={`w-5 h-5 shrink-0 text-[#8D99AE] transition-transform duration-300 ${
                    isExpanded ? "rotate-180" : ""
                  }`}
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth="2"
                    d="M19 9l-7 7-7-7"
                  />
                </svg>
              </button>

              {isExpanded && (
                <div className="px-6 pb-6 border-t border-white/5 pt-4 space-y-3 text-sm">
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div className="bg-[#1A1A2E]/50 rounded-lg p-3">
                      <span className="text-xs text-[#8D99AE] block">{t.section6.estimatedCost}</span>
                      <span className="text-[#EAEAEA] font-mono">{rec.cost}</span>
                    </div>
                    <div className="bg-[#1A1A2E]/50 rounded-lg p-3">
                      <span className="text-xs text-[#8D99AE] block">{t.section6.impact}</span>
                      <span className="text-[#EAEAEA]">{rec.impact}</span>
                    </div>
                    <div className="bg-[#1A1A2E]/50 rounded-lg p-3">
                      <span className="text-xs text-[#8D99AE] block">{t.section6.responsible}</span>
                      <span className="text-[#EAEAEA] text-xs">{rec.responsible}</span>
                    </div>
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </section>
  );
}
