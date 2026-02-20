import Navbar from "../components/Navbar";
import ScanBox from "../components/ScanBox";
import Pricing from "../components/Pricing";

export default function Page() {
  return (
    <div className="bg">
      <Navbar />

      <section className="hero">
        <h1>BlockGuard</h1>
        <p className="subtitle">
          SCAN|SECURE|DEPLOY
        </p>
        <ScanBox />
      </section>

      <Pricing />
    </div>
  );
}
