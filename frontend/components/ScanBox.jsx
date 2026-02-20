"use client";
import { useState } from "react";

export default function ScanBox() {
  const [code, setCode] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const scan = async () => {
    setError(null);
    setResult(null);

    const res = await fetch("http://127.0.0.1:8000/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code })
    });

    if (!res.ok) {
      const data = await res.json();
      setError(data.detail);
      return;
    }

    setResult(await res.json());
  };

  return (
    <div className="scanbox">
      <textarea
        placeholder="Paste Solidity contract here..."
        value={code}
        onChange={e => setCode(e.target.value)}
      />

      <button onClick={scan}>Run Free Scan</button>

      {error && <p className="error">{error}</p>}

      {result && (
        <div className="result">
          <h3>Risk Score: {result.risk_score}</h3>
          <p>Severity: {result.severity}</p>
          <ul>
            {result.issues.map((i, idx) => (
              <li key={idx}>
                <strong>{i.type}</strong> – {i.description}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
