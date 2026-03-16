import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { iretPorLocalidad, moransI } from "@/data/analysis";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell,
  ResponsiveContainer,
  RadarChart,
  Radar,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
} from "recharts";
import { useState } from "react";

function iretColor(iret: number): string {
  if (iret >= 80) return "#C8102E";
  if (iret >= 65) return "#FF6B35";
  if (iret >= 50) return "#FFA500";
  if (iret >= 30) return "#FFD700";
  return "#2ECC71";
}

type SortKey = "iret" | "victimizacion_pct" | "percep_barrio_pct" | "acudio_policia_pct";

const sortedDefault = [...iretPorLocalidad].sort((a, b) => b.iret - a.iret);

export default function TerritorySection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);
  const [selected, setSelected] = useState<number | null>(null);
  const [sortKey, setSortKey] = useState<SortKey>("iret");

  const sorted = [...iretPorLocalidad].sort(
    (a, b) => (b[sortKey] as number) - (a[sortKey] as number)
  );

  const selectedLoc = selected !== null ? iretPorLocalidad.find((l) => l.id === selected) : null;

  return (
    <section
      id="territory"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-6xl mx-auto"
    >
      <div
        className={`text-center mb-12 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section5.title}
        </h2>
        <p className="text-lg text-[#8D99AE]">{t.section5.subtitle}</p>
      </div>

      {/* Moran's I badge */}
      <div
        className={`flex justify-center mb-10 transition-all duration-700 delay-300 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        <div className="inline-flex items-center gap-3 px-5 py-3 rounded-full bg-[#1A1A2E]/60 border border-white/10">
          <span className="text-[#8D99AE] text-sm">
            I de Moran = <strong className="text-[#EAEAEA]">{moransI.I.toFixed(3)}</strong>
          </span>
          <span className="text-[#8D99AE] text-xs">p = {moransI.p_sim.toFixed(3)}</span>
          <span className="text-xs text-[#FFA500]">agrupamiento espacial</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* IRET grid */}
        <div
          className={`lg:col-span-2 transition-all duration-1000 delay-500 ${
            inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
          }`}
        >
          <div className="grid grid-cols-3 sm:grid-cols-4 gap-2">
            {sortedDefault.map((loc, idx) => {
              const color = iretColor(loc.iret);
              const isSelected = selected === loc.id;
              return (
                <button
                  key={loc.id}
                  onClick={() => setSelected(isSelected ? null : loc.id)}
                  className={`relative p-3 rounded-lg text-left transition-all duration-300 border-2 ${
                    isSelected
                      ? "border-[#EAEAEA] scale-105 z-10"
                      : "border-transparent hover:border-white/20"
                  }`}
                  style={{
                    backgroundColor: inView ? `${color}22` : "#1A1A2E",
                    transitionDelay: `${idx * 40}ms`,
                  }}
                  aria-label={`${loc.nombre} — IRET: ${loc.iret}`}
                >
                  <div
                    className="w-full h-1 rounded mb-2"
                    style={{ backgroundColor: inView ? color : "#333" }}
                  />
                  <span className="text-xs font-medium text-[#EAEAEA] line-clamp-1 block">
                    {loc.nombre}
                  </span>
                  <span className="text-xs font-mono" style={{ color }}>
                    IRET {loc.iret.toFixed(1)}
                  </span>
                </button>
              );
            })}
          </div>

          {/* Color legend */}
          <div className="mt-4 flex flex-wrap gap-3 text-xs text-[#8D99AE]">
            {[
              { label: "≥ 80 Crítico", color: "#C8102E" },
              { label: "65–80 Alto", color: "#FF6B35" },
              { label: "50–65 Medio-alto", color: "#FFA500" },
              { label: "30–50 Medio", color: "#FFD700" },
              { label: "< 30 Bajo", color: "#2ECC71" },
            ].map((l) => (
              <span key={l.label} className="flex items-center gap-1">
                <span
                  className="inline-block w-3 h-3 rounded-full"
                  style={{ backgroundColor: l.color }}
                />
                {l.label}
              </span>
            ))}
          </div>
        </div>

        {/* Detail panel */}
        <div
          className={`bg-[#1A1A2E]/50 rounded-xl p-5 border border-white/10 transition-all duration-500 ${
            selectedLoc ? "opacity-100" : "opacity-40"
          }`}
        >
          {selectedLoc ? (
            <>
              <h3
                className="text-xl font-bold mb-1"
                style={{ color: iretColor(selectedLoc.iret) }}
              >
                {selectedLoc.nombre}
              </h3>
              <p className="text-[#8D99AE] text-xs mb-4">IRET = {selectedLoc.iret}</p>
              <RadarChart
                outerRadius={70}
                width={210}
                height={210}
                data={[
                  { subject: "Percep. ciudad", value: selectedLoc.percep_ciudad_pct, fullMark: 100 },
                  { subject: "Percep. barrio", value: selectedLoc.percep_barrio_pct, fullMark: 100 },
                  { subject: "Victimización", value: selectedLoc.victimizacion_pct * 4, fullMark: 100 },
                  { subject: "Acudió policía", value: selectedLoc.acudio_policia_pct * 3, fullMark: 100 },
                ]}
              >
                <PolarGrid stroke="#ffffff15" />
                <PolarAngleAxis dataKey="subject" tick={{ fill: "#8D99AE", fontSize: 9 }} />
                <PolarRadiusAxis tick={{ fill: "#8D99AE", fontSize: 8 }} domain={[0, 100]} />
                <Radar
                  name={selectedLoc.nombre}
                  dataKey="value"
                  stroke={iretColor(selectedLoc.iret)}
                  fill={iretColor(selectedLoc.iret)}
                  fillOpacity={0.2}
                />
              </RadarChart>
              <div className="mt-3 space-y-2 text-xs">
                <StatRow label="Percep. ciudad" value={selectedLoc.percep_ciudad_pct} suffix="%" />
                <StatRow label="Percep. barrio" value={selectedLoc.percep_barrio_pct} suffix="%" />
                <StatRow label="Victimización" value={selectedLoc.victimizacion_pct} suffix="%" />
                <StatRow label="Acudió policía" value={selectedLoc.acudio_policia_pct} suffix="%" />
              </div>
            </>
          ) : (
            <p className="text-[#8D99AE] text-sm h-full flex items-center">
              {t.section5.detailPlaceholder}
            </p>
          )}
        </div>
      </div>

      {/* Sortable bar chart */}
      <div
        className={`mt-16 transition-all duration-1000 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <div className="flex flex-wrap gap-2 mb-4 justify-center">
          {(
            [
              { key: "iret", label: "IRET" },
              { key: "victimizacion_pct", label: "Victimización" },
              { key: "percep_barrio_pct", label: "Percep. barrio" },
              { key: "acudio_policia_pct", label: "Acudió policía" },
            ] as const
          ).map(({ key, label }) => (
            <button
              key={key}
              onClick={() => setSortKey(key)}
              className={`px-3 py-1 rounded text-xs font-medium border transition-all ${
                sortKey === key
                  ? "bg-[#C8102E] border-[#C8102E] text-white"
                  : "bg-transparent border-white/10 text-[#8D99AE] hover:border-white/20"
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <ResponsiveContainer width="100%" height={320}>
          <BarChart
            data={sorted}
            margin={{ top: 8, right: 8, left: 0, bottom: 80 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
            <XAxis
              dataKey="nombre"
              tick={{ fill: "#8D99AE", fontSize: 10 }}
              angle={-45}
              textAnchor="end"
              interval={0}
            />
            <YAxis tick={{ fill: "#8D99AE", fontSize: 10 }} />
            <Tooltip
              contentStyle={{
                background: "#1A1A2E",
                border: "1px solid #ffffff20",
                borderRadius: 8,
                color: "#EAEAEA",
              }}
              formatter={(v, _n, props) => [
                `${Number(v).toFixed(1)}`,
                `${(props.payload as { nombre?: string } | undefined)?.nombre} — ${sortKey === "iret" ? "IRET" : sortKey}`,
              ]}
            />
            <Bar dataKey={sortKey} radius={[4, 4, 0, 0]}>
              {sorted.map((entry) => (
                <Cell
                  key={entry.id}
                  fill={sortKey === "iret" ? iretColor(entry.iret) : "#3498DB"}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}

function StatRow({ label, value, suffix }: { label: string; value: number; suffix: string }) {
  return (
    <div className="flex justify-between">
      <span className="text-[#8D99AE]">{label}</span>
      <span className="font-mono text-[#EAEAEA]">
        {value.toFixed(1)}{suffix}
      </span>
    </div>
  );
}
