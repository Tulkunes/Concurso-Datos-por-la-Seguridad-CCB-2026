import Navigation from "@/components/Navigation";
import HeroSection from "@/components/sections/HeroSection";
import HookSection from "@/components/sections/HookSection";
import ProblemSection from "@/components/sections/ProblemSection";
import FindingSection from "@/components/sections/FindingSection";
import GenderSection from "@/components/sections/GenderSection";
import TerritorySection from "@/components/sections/TerritorySection";
import SolutionsSection from "@/components/sections/SolutionsSection";
import TechnicalSection from "@/components/sections/TechnicalSection";
import Footer from "@/components/Footer";

function App() {
  return (
    <>
      <Navigation />
      <main>
        <HeroSection />
        <HookSection />
        <ProblemSection />
        <FindingSection />
        <GenderSection />
        <TerritorySection />
        <SolutionsSection />
        <TechnicalSection />
      </main>
      <Footer />
    </>
  );
}

export default App;

