# BlockGuard: AI-Powered Smart Contract Security Auditor

BlockGuard is an observability and security tool designed to analyze Solidity smart contracts for vulnerabilities. It combines static analysis with an intelligent risk engine to provide developers with real-time insights into code safety and reliability.

## 🚀 Features

- **Automated Scanning:** Scans `.sol` files for common vulnerabilities (Reentrancy, Integer Overflow, etc.).
- **Intelligence Risk Engine:** Evaluates contract logic and assigns risk scores based on severity.
- **Modern Dashboard:** A clean, React-based (Next.js) interface for visualizing scan results.
- **RESTful API:** A FastAPI-powered backend for seamless integration with CI/CD pipelines.

## 🛠️ Technical Stack

- **Frontend:** Next.js, Tailwind CSS, Lucide React (Icons).
- **Backend:** Python (FastAPI).
- **Security Logic:** Custom Solidity analyzer and risk assessment algorithms.
- **Data Handling:** JSON-based telemetry for scan results.

## 📁 Project Structure

```text
├── backend/            # Python FastAPI service & Risk Engine
│   ├── app/
│   │   ├── analyzer/   # Solidity parsing logic
│   │   ├── intelligence/# AI and Risk scoring logic
│   │   └── scanner.py  # Entry point for file analysis
├── frontend/           # Next.js Web Dashboard
│   ├── components/     # UI Components (ScanBox, Navbar)
│   └── app/            # Application routes
