# StockAI — AI-Powered Stock Market Prediction Platform

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/python-3.12+-green)
![Next.js](https://img.shields.io/badge/Next.js-15-black)
![License](https://img.shields.io/badge/license-MIT-yellow)

> An institutional-grade AI platform for stock market prediction, technical analysis, and investment recommendations.

## 🏗️ Architecture

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js 15, TypeScript, Tailwind CSS |
| **Backend** | FastAPI, Python 3.12 |
| **Database** | PostgreSQL, Redis, MongoDB |
| **ML/AI** | PyTorch, scikit-learn, XGBoost, Transformers |
| **DevOps** | Docker, Kubernetes, GitHub Actions |

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- Node.js 20+
- Docker & Docker Compose

### 1. Clone & Configure

```bash
cp .env.example .env
# Edit .env with your API keys
```

### 2. Start with Docker

```bash
docker-compose up -d
```

### 3. Or Run Locally

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

### 4. Access

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📁 Project Structure

```
stock_agent/
├── backend/           # FastAPI backend
│   ├── app/
│   │   ├── api/       # REST endpoints
│   │   ├── core/      # Config, DB, security
│   │   ├── models/    # SQLAlchemy models
│   │   ├── schemas/   # Pydantic schemas
│   │   ├── services/  # Business logic
│   │   ├── ml/        # ML models & training
│   │   ├── data/      # Data pipeline
│   │   └── sentiment/ # NLP sentiment engine
│   ├── tests/
│   └── main.py
├── frontend/          # Next.js frontend
├── ml_pipeline/       # ML training pipeline
├── docker-compose.yml
└── .env.example
```

## 🔧 Development Phases

- [x] **Phase 1** — Project Foundation
- [ ] **Phase 2** — Data Pipeline & Historical Data
- [ ] **Phase 3** — Real-Time Market Dashboard
- [ ] **Phase 4** — ML Models (Traditional)
- [ ] **Phase 5** — Deep Learning Models
- [ ] **Phase 6** — Sentiment Analysis Engine
- [ ] **Phase 7** — Prediction Engine & Recommendations
- [ ] **Phase 8** — Backtesting & Risk Management
- [ ] **Phase 9** — Auth, Portfolio & Advanced Features
- [ ] **Phase 10** — Production Deployment

## 📄 License

MIT License
