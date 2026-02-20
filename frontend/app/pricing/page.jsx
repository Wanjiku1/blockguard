import Navbar from "../../components/Navbar";

export default function PricingPage() {
  return (
    <div className="bg">
      <Navbar />

      <section className="pricing-page">
        <h1>Pricing</h1>
        <p className="subtitle">
          Simple plans for builders, startups, and enterprises.
        </p>

        <div className="pricing-grid">
          <div className="pricing-card">
            <h2>Free</h2>
            <p className="price">$0</p>
            <ul>
              <li>1 Smart Contract Scan</li>
              <li>Basic vulnerability detection</li>
              <li>Public contract size limit</li>
            </ul>
            <button disabled>Free Plan</button>
          </div>

          <div className="pricing-card featured">
            <h2>Pro</h2>
            <p className="price">$29 / month</p>
            <ul>
              <li>Unlimited scans</li>
              <li>Advanced risk scoring</li>
              <li>Downloadable reports</li>
              <li>API access</li>
            </ul>
            <button>Upgrade</button>
          </div>

          <div className="pricing-card">
            <h2>Enterprise</h2>
            <p className="price">Custom</p>
            <ul>
              <li>CI/CD integration</li>
              <li>Private deployments</li>
              <li>Dedicated support</li>
            </ul>
            <button>Contact Sales</button>
          </div>
        </div>
      </section>
    </div>
  );
}
