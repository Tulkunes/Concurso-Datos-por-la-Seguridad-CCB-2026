import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { ibpvPorCiudad } from "@/data/analysis";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell,
  Legend,
  ResponsiveContainer,
  ScatterChart,
  Scatter,
  ReferenceLine,
} from "recharts";
import { useState } from "react";

type View = "ibpv" | "scatter";

const sorted = [...ibpvPorCiudad].sort((a, b) => b.ibpv - a.ibpv);

export default function ProblemSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);
  const [view, setView] = useState<View>("ibpv");

  return (
    <section
      id="problem"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-5xl mx-auto"
    >
      <div
        className={`text-center mb-12 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section2.title}
        </h2>
        <p className="text-lg text-[#8D99AE] max-w-3xl mx-auto">
          {t.section2.subtitle}
        </p>
      </div>

      {/* Toggle */}
      <div
        className={`flex justify-center gap-3 mb-8 transition-all duration-700 delay-300 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        <ViewBtn active={view === "ibpv"} onClick={() => setView("ibpv")}>
          IBPV por ciudad
        </ViewBtn>
        <ViewBtn
          active={view === "scatter"}
          onClick={() => setView("scatter")}
        >
          Percepción vs Victimización
        </ViewBtn>
      </div>

      <div
        className={`transition-all duration-1000 delay-500 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        {view === "ibpv" ? <IbpvChart /> : <ScatterView />}
      </div>

      <p className="text-xs text-[#8D99AE] text-center mt-4">
        {t.section2.source}
      </p>

      <div
        className={`mt-14 transition-all duration-1000 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <blockquote className="text-xl md:text-2xl text-[#EAEAEA] italic max-w-3xl mx-auto border-l-4 border-[#C8102E] pl-6">
          {t.section2.bridgeText}
        </blockquote>
        <p className="mt-4 text-center text-sm text-[#FFA500] max-w-xl mx-auto">
          {t.section2.convergenceWarning}
        </p>
      </div>
    </section>
  );
}

function IbpvChart() {
  return (
    <ResponsiveContainer width="100%" height={420}>
      <BarChart
        data={sorted}
        layout="vertical"
        margin={{ top: 4, right: 60, left: 100, bottom: 4 }}
      >
        <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" horizontal={false} />
        <XAxis
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 11 }}
          domain={[-5, 75]}
          tickFormatter={(v) => `${v} pp`}
        />
        <YAxis
          type="category"
          dataKey="ciudad"
          tick={(props: unknown) => {
            const { x, y, payload } = props as { x: number; y: number; payload: { value: string } };
            return (
              <text
                x={x - 4}
                y={y}
                dy={4}
                textAnchor="end"
                fill={
                  payload.value === "Bogotá D.C." ? "#C8102E" : "#8D99AE"
                }
                fontSize={12}
                fontWeight={payload.value === "Bogotá D.C." ? "bold" : "normal"}
              >
                {payload.value}
              </text>
            );
          }}
          width={95}
        />
        <Tooltip
          contentStyle={{
            background: "#1A1A2E",
            border: "1px solid #ffffff20",
            borderRadius: 8,
            color: "#EAEAEA",
          }}
          formatter={(v) => [`${Number(v).toFixed(1)} pp`, "IBPV"]}
        />
        <Bar dataKey="ibpv" radius={[0, 4, 4, 0]}>
          {sorted.map((entry) => (
            <Cell
              key={entry.ciudad}
              fill={
                entry.ciudad === "Bogotá D.C."
                  ? "#C8102E"
                  : entry.ibpv < 0
                  ? "#8D99AE"
                  : "#3498DB"
              }
            />
          ))}
        </Bar>
        <ReferenceLine x={0} stroke="#ffffff30" />
      </BarChart>
    </ResponsiveContainer>
  );
}

function ScatterView() {
  const data = [...ibpvPorCiudad].map((d) => ({
    ...d,
    isBogota: d.ciudad === "Bogotá D.C.",
  }));
  const max = Math.max(...data.map((d) => Math.max(d.percep_pct, d.victim_pct))) + 5;
  return (
    <ResponsiveContainer width="100%" height={400}>
      <ScatterChart margin={{ top: 20, right: 20, bottom: 20, left: 30 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
        <XAxis
          dataKey="victim_pct"
          name="Victimización"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 11 }}
          domain={[0, Math.ceil(max / 5) * 5]}
          label={{ value: "Victimización (%)", position: "insideBottom", offset: -8, fill: "#8D99AE", fontSize: 12 }}
        />
        <YAxis
          dataKey="percep_pct"
          name="Percepción"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 11 }}
          domain={[0, Math.ceil(max / 5) * 5]}
          label={{ value: "Percepción (%)", angle: -90, position: "insideLeft", offset: 10, fill: "#8D99AE", fontSize: 12 }}
        />
        <Tooltip
          cursor={{ strokeDasharray: "3 3" }}
          contentStyle={{
            background: "#1A1A2E",
            border: "1px solid #ffffff20",
            borderRadius: 8,
            color: "#EAEAEA",
          }}
          formatter={(_v, name, props) => {
            const d = props.payload;
            if (!d) return ["-", name];
            return [
              `${d.ciudad}: percep ${d.percep_pct.toFixed(1)}%, victim ${d.victim_pct.toFixed(1)}%, IBPV ${d.ibpv.toFixed(1)} pp`,
              "",
            ];
          }}
        />
        <ReferenceLine
          segment={[{ x: 0, y: 0 }, { x: max, y: max }]}
          stroke="#ffffff20"
          strokeDasharray="6 3"
          label={{ value: "IBPV = 0", fill: "#8D99AE", fontSize: 10 }}
        />
        <Scatter data={data}>
          {data.map((entry) => (
            <Cell
              key={entry.ciudad}
              fill={entry.isBogota ? "#C8102E" : "#3498DB"}
            />
          ))}
        </Scatter>
        <Legend
          formatter={() => "Ciudad (● rojo = Bogotá)"}
          wrapperStyle={{ fontSize: 11, color: "#8D99AE" }}
        />
      </ScatterChart>
    </ResponsiveContainer>
  );
}

function ViewBtn({
  active,
  onClick,
  children,
}: {
  active: boolean;
  onClick: () => void;
  children: React.ReactNode;
}) {
  return (
    <button
      onClick={onClick}
      className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
        active
          ? "bg-[#C8102E] text-white"
          : "bg-[#1A1A2E]/60 text-[#8D99AE] border border-white/10 hover:border-white/20"
      }`}
    >
      {children}
    </button>
  );
}
