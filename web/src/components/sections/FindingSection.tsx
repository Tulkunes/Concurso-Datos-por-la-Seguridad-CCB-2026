import { useI18n } from "@/i18n";
import { useInView } from "@/hooks/useAnimations";
import { confianzaVsIbpv, correlacionesCancel } from "@/data/analysis";
import {
  ScatterChart,
  Scatter,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Cell,
  ResponsiveContainer,
  ReferenceLine,
  Label,
} from "recharts";
import { useState } from "react";

type ChainLink = 0 | 1 | 2;

export default function FindingSection() {
  const { t } = useI18n();
  const { ref, inView } = useInView(0.1);
  const [active, setActive] = useState<ChainLink>(0);

  const links = [
    {
      title: t.section3.link1Title,
      stat: t.section3.link1Stat,
      desc: t.section3.link1Description,
      sig: true,
    },
    {
      title: t.section3.link2Title,
      stat: t.section3.link2Stat,
      desc: t.section3.link2Description,
      sig: true,
    },
    {
      title: t.section3.link3Title,
      stat: t.section3.link3Stat,
      desc: t.section3.link3Description,
      sig: false,
    },
  ];

  return (
    <section
      id="finding"
      ref={ref}
      className="min-h-screen px-6 py-20 max-w-5xl mx-auto"
    >
      <div
        className={`text-center mb-12 transition-all duration-1000 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <h2 className="text-3xl md:text-5xl font-bold text-[#EAEAEA] mb-4">
          {t.section3.title}
        </h2>
        <p className="text-lg text-[#8D99AE]">{t.section3.subtitle}</p>
      </div>

      {/* Chain steps */}
      <div
        className={`flex flex-wrap justify-center items-center gap-2 mb-10 transition-all duration-1000 delay-300 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {t.section3.chain.map((step: string, i: number) => (
          <div key={step} className="flex items-center gap-2">
            <span className="px-4 py-2 rounded-full text-sm font-semibold bg-[#1A1A2E] border border-[#C8102E]/40 text-[#EAEAEA]">
              {step}
            </span>
            {i < t.section3.chain.length - 1 && (
              <span className="text-[#C8102E] text-xl">→</span>
            )}
          </div>
        ))}
      </div>

      {/* Link selector */}
      <div
        className={`flex flex-wrap justify-center gap-3 mb-8 transition-all duration-700 delay-500 ${
          inView ? "opacity-100" : "opacity-0"
        }`}
      >
        {links.map((link, i) => (
          <button
            key={i}
            onClick={() => setActive(i as ChainLink)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-all border ${
              active === i
                ? link.sig
                  ? "bg-[#C8102E] border-[#C8102E] text-white"
                  : "bg-[#8D99AE]/20 border-[#8D99AE] text-[#8D99AE]"
                : "bg-[#1A1A2E]/60 border-white/10 text-[#8D99AE] hover:border-white/20"
            }`}
          >
            {link.title}
          </button>
        ))}
      </div>

      {/* Active link detail */}
      <div
        className={`transition-all duration-700 delay-700 ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-start">
          {/* Stat card */}
          <div
            className={`rounded-xl p-6 border ${
              links[active].sig
                ? "border-[#C8102E]/40 bg-[#C8102E]/5"
                : "border-[#8D99AE]/30 bg-[#8D99AE]/5"
            }`}
          >
            <p
              className={`text-2xl font-bold font-mono mb-3 ${
                links[active].sig ? "text-[#C8102E]" : "text-[#8D99AE]"
              }`}
            >
              {links[active].stat}
            </p>
            {!links[active].sig && (
              <span className="inline-block px-3 py-1 rounded text-xs font-bold bg-[#8D99AE]/20 text-[#8D99AE] mb-3">
                {t.section3.notSignificant}
              </span>
            )}
            <p className="text-[#8D99AE] text-sm">{links[active].desc}</p>
          </div>

          {/* Chart */}
          <div className="h-[280px]">
            {active === 0 && <ConfianzaIbpvChart />}
            {active === 1 && <PercepCancelChart />}
            {active === 2 && <VictimCancelChart />}
          </div>
        </div>
      </div>

      {/* Conclusion */}
      <div
        className={`mt-16 transition-all duration-1000 delay-[900ms] ${
          inView ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <blockquote className="text-xl md:text-2xl text-[#EAEAEA] font-semibold max-w-3xl mx-auto border-l-4 border-[#C8102E] pl-6 italic">
          {t.section3.conclusion}
        </blockquote>
      </div>
    </section>
  );
}

function ConfianzaIbpvChart() {
  const data = confianzaVsIbpv
    .filter((d) => d.ibpv !== null)
    .map((d) => ({ ...d, ibpv: d.ibpv as number }));
  return (
    <ResponsiveContainer width="100%" height="100%">
      <ScatterChart margin={{ top: 10, right: 20, bottom: 30, left: 10 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
        <XAxis
          dataKey="confianza_pct"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
          domain={[10, 50]}
        >
          <Label value="Confianza policial (%)" position="insideBottom" offset={-15} fill="#8D99AE" fontSize={11} />
        </XAxis>
        <YAxis
          dataKey="ibpv"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
          domain={[-5, 75]}
        >
          <Label value="IBPV (pp)" angle={-90} position="insideLeft" offset={15} fill="#8D99AE" fontSize={11} />
        </YAxis>
        <Tooltip
          contentStyle={{ background: "#1A1A2E", border: "1px solid #ffffff20", borderRadius: 8, color: "#EAEAEA" }}
          formatter={(_v, _n, props) => {
            const d = props.payload;
            return [`${d?.ciudad}: confianza ${d?.confianza_pct?.toFixed(1)}%, IBPV ${d?.ibpv?.toFixed(1)} pp`, ""];
          }}
        />
        <Scatter data={data}>
          {data.map((entry) => (
            <Cell key={entry.ciudad} fill={entry.highlight === "bogota" ? "#C8102E" : "#3498DB"} />
          ))}
        </Scatter>
      </ScatterChart>
    </ResponsiveContainer>
  );
}

function PercepCancelChart() {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <ScatterChart margin={{ top: 10, right: 20, bottom: 30, left: 10 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
        <XAxis
          dataKey="percep_inseg_pct"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
          domain={[86, 99]}
        >
          <Label value="Percepción inseguridad (%)" position="insideBottom" offset={-15} fill="#8D99AE" fontSize={11} />
        </XAxis>
        <YAxis
          dataKey="tasa_cancelacion"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
        >
          <Label value="Tasa cancelación (%)" angle={-90} position="insideLeft" offset={15} fill="#8D99AE" fontSize={11} />
        </YAxis>
        <Tooltip
          contentStyle={{ background: "#1A1A2E", border: "1px solid #ffffff20", borderRadius: 8, color: "#EAEAEA" }}
          formatter={(_v, _n, props) => {
            const d = props.payload;
            return [`${d?.localidad}: percep ${d?.percep_inseg_pct?.toFixed(1)}%, cancel ${d?.tasa_cancelacion?.toFixed(3)}%`, ""];
          }}
        />
        <Scatter data={correlacionesCancel as unknown as Record<string, unknown>[]}>
          {(correlacionesCancel as readonly { tasa_cancelacion: number }[]).map((_entry, i) => (
            <Cell key={i} fill="#C8102E" />
          ))}
        </Scatter>
        <ReferenceLine
          stroke="#C8102E"
          strokeDasharray="4 2"
          segment={[
            { x: 88, y: 0.18 },
            { x: 98, y: 0.55 },
          ]}
        />
      </ScatterChart>
    </ResponsiveContainer>
  );
}

function VictimCancelChart() {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <ScatterChart margin={{ top: 10, right: 20, bottom: 30, left: 10 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" />
        <XAxis
          dataKey="victimizacion_pct"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
          domain={[8, 22]}
        >
          <Label value="Victimización (%)" position="insideBottom" offset={-15} fill="#8D99AE" fontSize={11} />
        </XAxis>
        <YAxis
          dataKey="tasa_cancelacion"
          type="number"
          tick={{ fill: "#8D99AE", fontSize: 10 }}
        >
          <Label value="Tasa cancelación (%)" angle={-90} position="insideLeft" offset={15} fill="#8D99AE" fontSize={11} />
        </YAxis>
        <Tooltip
          contentStyle={{ background: "#1A1A2E", border: "1px solid #ffffff20", borderRadius: 8, color: "#EAEAEA" }}
          formatter={(_v, _n, props) => {
            const d = props.payload;
            return [`${d?.localidad}: victim ${d?.victimizacion_pct?.toFixed(1)}%, cancel ${d?.tasa_cancelacion?.toFixed(3)}%`, ""];
          }}
        />
        <Scatter data={correlacionesCancel as unknown as Record<string, unknown>[]}>
          {(correlacionesCancel as readonly { tasa_cancelacion: number }[]).map((_entry, i) => (
            <Cell key={i} fill="#8D99AE" />
          ))}
        </Scatter>
      </ScatterChart>
    </ResponsiveContainer>
  );
}
