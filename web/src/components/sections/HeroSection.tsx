import DataGridHero from "@/components/ui/data-grid-hero";
import { useI18n } from "@/i18n";
import { ChevronDown } from "lucide-react";

export default function HeroSection() {
  const { t } = useI18n();

  return (
    <section id="home" className="relative">
      <DataGridHero
        rows={25}
        cols={35}
        spacing={4}
        duration={5.0}
        color="hsl(0, 80%, 45%)"
        animationType="pulse"
        pulseEffect={true}
        mouseGlow={true}
        opacityMin={0.03}
        opacityMax={0.5}
        background="#1A1A2E"
      >
        {/* Tulkun SVG silhouette */}
        <div className="mb-6 opacity-20" aria-hidden="true">
          <svg
            viewBox="0 0 800 200"
            className="w-[min(90vw,600px)] h-auto"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <path
              d="M400 30 C350 10, 280 5, 220 30 C180 45, 150 70, 140 100 C135 115, 140 130, 155 140 C170 148, 195 150, 220 145 C250 138, 270 125, 285 110 L295 100 C310 90, 330 85, 350 85 L380 87 C390 88, 400 90, 410 92 L440 97 C460 100, 480 98, 495 90 C510 82, 520 70, 535 65 C555 58, 580 60, 600 70 C620 80, 635 95, 640 115 C643 128, 638 142, 625 150 C612 158, 595 158, 580 152 L560 143 C545 137, 535 128, 530 115 L528 108 C525 95, 515 85, 500 82 L480 80 C465 80, 450 85, 440 95 L420 120 C410 132, 395 140, 378 142 L340 145 C310 146, 280 140, 260 125 L240 112 C225 102, 205 98, 185 100 C170 102, 158 110, 155 120"
              stroke="#C8102E"
              strokeWidth="2.5"
              strokeLinecap="round"
              opacity="0.7"
            />
            {/* Tail fin */}
            <path
              d="M155 120 C145 135, 130 145, 110 148 C95 150, 80 145, 72 135 C65 125, 68 112, 78 105 C88 98, 102 98, 112 104 L130 115"
              stroke="#C8102E"
              strokeWidth="2"
              strokeLinecap="round"
              opacity="0.5"
            />
            {/* Eye */}
            <circle cx="595" cy="108" r="4" fill="#C8102E" opacity="0.8" />
            {/* Pectoral fin */}
            <path
              d="M420 120 C430 140, 425 160, 410 170 C400 176, 388 174, 382 165 C378 158, 382 148, 392 142"
              stroke="#C8102E"
              strokeWidth="1.5"
              strokeLinecap="round"
              opacity="0.4"
            />
          </svg>
        </div>

        <h1 className="!text-[clamp(3rem,8vw,6rem)] !font-extrabold tracking-[0.08em] bg-gradient-to-r from-[#C8102E] via-[#EAEAEA] to-[#0F3460] bg-clip-text text-transparent">
          {t.hero.team}
        </h1>

        <p className="text-lg md:text-xl opacity-80 tracking-wide mt-2">
          {t.hero.university}
        </p>

        <div className="flex flex-wrap justify-center gap-4 md:gap-8 mt-6 text-sm md:text-base opacity-70">
          {t.hero.members.map((name) => (
            <span key={name} className="whitespace-nowrap">{name}</span>
          ))}
        </div>

        <p className="mt-8 text-xs md:text-sm opacity-50 max-w-lg tracking-wider uppercase">
          {t.hero.event}
        </p>

        <a
          href="#hook"
          className="mt-12 flex flex-col items-center gap-2 opacity-50 hover:opacity-80 transition-opacity"
          aria-label={t.hero.scroll}
        >
          <span className="text-xs tracking-widest uppercase">{t.hero.scroll}</span>
          <ChevronDown className="w-5 h-5 animate-bounce" />
        </a>
      </DataGridHero>
    </section>
  );
}
