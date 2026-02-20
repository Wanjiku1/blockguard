export default function Pricing() {
  return (
    <section id="pricing" className="pricing">
      <h2>Pricing</h2>

      <div className="plans">
        <div className="card">
          <h3>Free</h3>
          <p>1 scan</p>
          <p>Basic report</p>
          <p>$0</p>
        </div>

        <div className="card highlight">
          <h3>Pro</h3>
          <p>Unlimited scans</p>
          <p>Detailed reports</p>
          <p>API access</p>
          <p>$19 / month</p>
        </div>

        <div className="card">
          <h3>Enterprise</h3>
          <p>CI/CD integration</p>
          <p>Multi-chain</p>
          <p>Custom pricing</p>
        </div>
      </div>
    </section>
  );
}
