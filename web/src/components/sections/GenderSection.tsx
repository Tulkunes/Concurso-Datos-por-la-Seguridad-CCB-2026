import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { costoEconomico, indicadoresGenero, generoLocalidades } from "@/data/analysis";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Cell,
} from "recharts";
import { useState } from "react";

const paradoxData = [
  { metric: "Victimización (%)", hombre: 16.41, mujer: 13.14 },
  { metric: "Percepción inseg. (%)", hombre: 95.0, mujer: 96.9 },
  { metric: "Cancelación empresas (%)", hombre: 0.285, mujer: 0.471 },
];

const estructuralData = [
  {
    indicador: "Cuidado no remunerado",
    mujer: indicadoresGenero.actividades_cuidado_pct,
    hombre: 54.0,
  },
  {
    indicador: "Irrespeto callejero",
    mujer: indicadoresGenero.irrespeto_calle_pct,
    hombre: 18.1,
  },
  {
    indicador: "Cuenta bancaria",
    mujer: indicadoresGenero.cuenta_bancaria_pct,
    hombre: 69.1,
  },
];

type Tab = "paradoja" | "estructural" | "localidades";

export default function GenderSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);
  const [tab, setTab] = useState<Tab>("paradoja");

  return (
    <section
      id="gender"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-5xl mx-auto"
    >
      <div
        className={`text-center mb-12 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section4.title}
        </h2>
        <p className="text-lg text-[#8D99AE]">{t.section4.subtitle}</p>
      </div>

      {/* Tabs */}
      <div
        className={`flex flex-wrap justify-center gap-3 mb-8 transition-all duration-700 delay-300 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {(
          [
            { key: "paradoja", label: "Paradoja de género" },
            { key: "estructural", label: "Factores estructurales" },
            { key: "localidades", label: "Por localidad" },
          ] as const
        ).map(({ key, label }) => (
          <button
            key={key}
            onClick={() => setTab(key)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-all border ${
              tab === key
                ? "bg-[#C8102E] border-[#C8102E] text-white"
                : "bg-[#1A1A2E]/60 border-white/10 text-[#8D99AE] hover:border-white/20"
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      <div
        className={`transition-all duration-700 delay-500 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        {tab === "paradoja" && <ParadoxChart />}
        {tab === "estructural" && <EstructuralChart />}
        {tab === "localidades" && <LocalidadesChart />}
      </div>

      {/* Ratio highlight */}
      <div
        className={`mt-10 flex flex-col sm:flex-row gap-6 justify-center transition-all duration-1000 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        <RatioCard
          label="Ratio F/M cancelación"
          value={`${costoEconomico.ratio_fm.toFixed(2)}×`}
          sub="Empresas femeninas cierran 1.65× más que masculinas"
          color="#C8102E"
        />
        <RatioCard
          label="Empresas afectadas/año"
          value={costoEconomico.exceso_anual.toLocaleString("es-CO")}
          sub="Cierres en exceso atribuibles a la brecha de género"
          color="#FF6B35"
        />
        <RatioCard
          label="Costo salarial anual"
          value="$150,441M COP"
          sub="Masa salarial anual de empleos perdidos por la brecha"
          color="#FFA500"
        />
      </div>

      <p
        className={`mt-10 text-center text-[#8D99AE] text-sm transition-all duration-1000 delay-[900ms] italic max-w-3xl mx-auto ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {t.section4.closing}
      </p>
    </section>
  );
}

function ParadoxChart() {
  return (
    <div>
      <p className="text-center text-[#FF69B4] font-semibold mb-6">
        Menos victimizadas → Más temor → {costoEconomico.ratio_fm.toFixed(2)}× más cancelación
      </p>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart
          data={paradoxData}
          margin={{ top: 8, right: 20, left: 0, bottom: 8 }}
        >
          <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
          <XAxis dataKey="metric" tick={{ fill: "#8D99AE", fontSize: 11 }} />
          <YAxis tick={{ fill: "#8D99AE", fontSize: 11 }} />
          <Tooltip
            contentStyle={{
              background: "#1A1A2E",
              border: "1px solid #ffffff20",
              borderRadius: 8,
              color: "#EAEAEA",
            }}
          />
          <Legend wrapperStyle={{ fontSize: 12, color: "#EAEAEA" }} />
          <Bar dataKey="hombre" name="Hombres" fill="#0F3460" radius={[3, 3, 0, 0]} />
          <Bar dataKey="mujer" name="Mujeres" fill="#C8102E" radius={[3, 3, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
      <p className="text-xs text-center text-[#8D99AE] mt-2">
        Fuente: EPV CCB 2024, Dinámica Empresarial CCB enero 2026
      </p>
    </div>
  );
}

function EstructuralChart() {
  return (
    <div>
      <p className="text-center text-[#8D99AE] text-sm mb-6">
        Factores estructurales que explican la mayor vulnerabilidad empresarial femenina
      </p>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart
          data={estructuralData}
          layout="vertical"
          margin={{ top: 8, right: 40, left: 140, bottom: 8 }}
        >
          <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" horizontal={false} />
          <XAxis
            type="number"
            tick={{ fill: "#8D99AE", fontSize: 11 }}
            tickFormatter={(v) => `${v}%`}
            domain={[0, 100]}
          />
          <YAxis
            type="category"
            dataKey="indicador"
            tick={{ fill: "#8D99AE", fontSize: 11 }}
            width={135}
          />
          <Tooltip
            contentStyle={{
              background: "#1A1A2E",
              border: "1px solid #ffffff20",
              borderRadius: 8,
              color: "#EAEAEA",
            }}
            formatter={(v) => [`${Number(v).toFixed(1)}%`]}
          />
          <Legend wrapperStyle={{ fontSize: 12, color: "#EAEAEA" }} />
          <Bar dataKey="hombre" name="Hombres" fill="#0F3460" radius={[0, 3, 3, 0]} />
          <Bar dataKey="mujer" name="Mujeres" fill="#C8102E" radius={[0, 3, 3, 0]} />
        </BarChart>
      </ResponsiveContainer>
      <p className="text-xs text-center text-[#8D99AE] mt-2">
        Fuente: EMU / EPV 2025 — Indicadores calculados con metodología ponderada
      </p>
    </div>
  );
}

function LocalidadesChart() {
  const [metric, setMetric] = useState<"victimizacion" | "percep" | "confianza">("percep");
  const chartData = generoLocalidades.map((d) => ({
    name: d.localidad.length > 10 ? d.localidad.slice(0, 10) + "…" : d.localidad,
    fullName: d.localidad,
    hombre:
      metric === "victimizacion"
        ? d.hombre_victimizacion
        : metric === "percep"
        ? d.hombre_percep
        : d.hombre_confianza,
    mujer:
      metric === "victimizacion"
        ? d.mujer_victimizacion
        : metric === "percep"
        ? d.mujer_percep
        : d.mujer_confianza,
  }));

  return (
    <div>
      <div className="flex justify-center gap-2 mb-4 flex-wrap">
        {(
          [
            { key: "percep", label: "Percepción inseguridad" },
            { key: "victimizacion", label: "Victimización" },
            { key: "confianza", label: "Confianza policial" },
          ] as const
        ).map(({ key, label }) => (
          <button
            key={key}
            onClick={() => setMetric(key)}
            className={`px-3 py-1 rounded text-xs font-medium border transition-all ${
              metric === key
                ? "bg-[#0F3460] border-[#0F3460] text-white"
                : "bg-transparent border-white/10 text-[#8D99AE] hover:border-white/20"
            }`}
          >
            {label}
          </button>
        ))}
      </div>
      <ResponsiveContainer width="100%" height={340}>
        <BarChart
          data={chartData}
          margin={{ top: 8, right: 8, left: 0, bottom: 60 }}
        >
          <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
          <XAxis
            dataKey="name"
            tick={{ fill: "#8D99AE", fontSize: 10 }}
            angle={-40}
            textAnchor="end"
            interval={0}
          />
          <YAxis tick={{ fill: "#8D99AE", fontSize: 10 }} tickFormatter={(v) => `${v.toFixed(0)}%`} />
          <Tooltip
            contentStyle={{ background: "#1A1A2E", border: "1px solid #ffffff20", borderRadius: 8, color: "#EAEAEA" }}
            formatter={(v, name, props) => [
              `${Number(v).toFixed(1)}%`,
              `${name === "hombre" ? "Hombres" : "Mujeres"} — ${(props.payload as { fullName?: string } | undefined)?.fullName}`,
            ]}
          />
          <Legend
            formatter={(v) => (v === "hombre" ? "Hombres" : "Mujeres")}
            wrapperStyle={{ fontSize: 12, color: "#EAEAEA" }}
          />
          <Bar dataKey="hombre" name="hombre" fill="#0F3460" radius={[3, 3, 0, 0]}>
            {chartData.map((_, i) => (
              <Cell key={i} fill="#0F3460" />
            ))}
          </Bar>
          <Bar dataKey="mujer" name="mujer" fill="#C8102E" radius={[3, 3, 0, 0]}>
            {chartData.map((_, i) => (
              <Cell key={i} fill="#C8102E" />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

function RatioCard({
  label,
  value,
  sub,
  color,
}: {
  label: string;
  value: string;
  sub: string;
  color: string;
}) {
  return (
    <div
      className="rounded-xl p-5 border border-white/10 bg-[#1A1A2E]/60 flex flex-col gap-1 flex-1 min-w-[200px]"
      style={{ borderLeftColor: color, borderLeftWidth: 3 }}
    >
      <span className="text-xs text-[#8D99AE] uppercase tracking-wide">{label}</span>
      <span className="text-2xl font-bold font-mono" style={{ color }}>
        {value}
      </span>
      <span className="text-xs text-[#8D99AE]">{sub}</span>
    </div>
  );
}
