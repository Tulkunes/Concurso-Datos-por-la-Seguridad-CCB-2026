import { useI18n } from "@/i18n";
import { useInView, useCountUp } from "@/hooks/useAnimations";
import { costoEconomico, escenariosCancel } from "@/data/analysis";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell,
  ResponsiveContainer,
} from "recharts";

const COLORS = ["#C8102E", "#FF6B35", "#FFA500"];

const scenarioData = escenariosCancel.map((s, i) => ({
  name: s.nombre.split("(")[0].trim(),
  detail: s.nombre,
  empresas: Math.round(s.empresas_preservadas),
  color: COLORS[i],
}));

export default function HookSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.15);
  const count = useCountUp(
    Math.round(costoEconomico.exceso_anual),
    2.0,
    inView
  );

  return (
    <section
      id="hook"
      ref={ref}
      className="min-h-screen flex flex-col items-center justify-center px-6 py-24 max-w-5xl mx-auto"
    >
      {/* Big counter */}
      <div
        className={`text-center mb-4 transition-all duration-1000 ${
          inView ? "opacity-100 scale-100" : "opacity-0 scale-90"
        }`}
      >
        <span className="text-[clamp(5rem,18vw,12rem)] font-extrabold font-mono leading-none bg-gradient-to-r from-[#C8102E] to-[#FF6B35] bg-clip-text text-transparent tabular-nums">
          {count.toLocaleString("es-CO")}
        </span>
      </div>

      <p
        className={`text-xl md:text-2xl text-center text-[#EAEAEA] max-w-2xl mb-3 transition-all duration-1000 delay-300 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-4"
        }`}
      >
        {t.section1.subtitle}
      </p>

      <p
        className={`text-sm md:text-base text-center text-[#8D99AE] max-w-xl mb-12 transition-all duration-1000 delay-500 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {t.section1.followup}
      </p>

      {/* Key metrics row */}
      <div
        className={`grid grid-cols-1 sm:grid-cols-3 gap-6 w-full mb-16 transition-all duration-1000 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        <MetricCard
          value="1.65×"
          label="más cancelación femenina que masculina"
          sub={`${costoEconomico.tasa_cancelacion_femenino_pct}% vs ${costoEconomico.tasa_cancelacion_masculino_pct}%`}
          color="#C8102E"
        />
        <MetricCard
          value="8,807"
          label="empleos perdidos por año"
          sub="por la brecha de género en cancelación"
          color="#FF6B35"
        />
        <MetricCard
          value="$150,441M"
          label="COP en masa salarial"
          sub="costo anual calculado con registros CCB 2026"
          color="#FFA500"
        />
      </div>

      {/* Scenarios bar chart */}
      <div
        className={`w-full transition-all duration-1000 delay-[900ms] ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        <h3 className="text-lg font-semibold text-center text-[#EAEAEA] mb-2">
          Empresas preservadas según escenario de intervención
        </h3>
        <p className="text-xs text-center text-[#8D99AE] mb-6">
          {t.section1.tooltip}
        </p>

        <ResponsiveContainer width="100%" height={220}>
          <BarChart
            data={scenarioData}
            margin={{ top: 8, right: 24, left: 0, bottom: 40 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#ffffff15" />
            <XAxis
              dataKey="name"
              tick={{ fill: "#8D99AE", fontSize: 11 }}
              angle={-15}
              textAnchor="end"
              interval={0}
            />
            <YAxis
              tick={{ fill: "#8D99AE", fontSize: 11 }}
              tickFormatter={(v) => v.toLocaleString("es-CO")}
            />
            <Tooltip
              contentStyle={{
                background: "#1A1A2E",
                border: "1px solid #ffffff20",
                borderRadius: 8,
                color: "#EAEAEA",
              }}
              formatter={(v, _n, props) => [
                Number(v).toLocaleString("es-CO") + " empresas",
                (props.payload as { detail?: string } | undefined)?.detail ?? "",
              ]}
            />
            <Bar dataKey="empresas" radius={[4, 4, 0, 0]}>
              {scenarioData.map((entry, i) => (
                <Cell key={i} fill={entry.color} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}

function MetricCard({
  value,
  label,
  sub,
  color,
}: {
  value: string;
  label: string;
  sub: string;
  color: string;
}) {
  return (
    <div
      className="rounded-xl p-5 border border-white/10 bg-[#1A1A2E]/60 flex flex-col gap-1"
      style={{ borderLeftColor: color, borderLeftWidth: 3 }}
    >
      <span className="text-2xl font-bold font-mono" style={{ color }}>
        {value}
      </span>
      <span className="text-sm text-[#EAEAEA] font-medium">{label}</span>
      <span className="text-xs text-[#8D99AE]">{sub}</span>
    </div>
  );
}
