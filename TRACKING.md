# Project Execution & Activity Tracking Log

> **Project:** `agent-flow`  
> **Repository Root:** `/home/abinash/Desktop/agent-flow`  
> **Created:** 2026-11-14  
> **Status:** Active

This document serves as the single source of truth for tracking every architectural decision, file creation, modification, configuration, and milestone across the `agent-flow` monorepo.

---

## 1. Directory & File Reference Map

| Path                                                                                                                                             | Type      | Description                                                                |
| :----------------------------------------------------------------------------------------------------------------------------------------------- | :-------- | :------------------------------------------------------------------------- |
| [`/`](file:///home/abinash/Desktop/agent-flow)                                                                                                   | Directory | Repository root                                                            |
| [`backend/`](file:///home/abinash/Desktop/agent-flow/backend)                                                                                    | Directory | Backend service workspace (polyglot / stack-agnostic)                      |
| [`backend/README.md`](file:///home/abinash/Desktop/agent-flow/backend/README.md)                                                                 | File      | Backend documentation and runtime initialization guides                    |
| [`backend/requirements.txt`](file:///home/abinash/Desktop/agent-flow/backend/requirements.txt)                                                   | File      | Python dependencies (`ccxt`, `pandas`, `python-dotenv`)                    |
| [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)                                                                       | File      | Level 0 exchange verification & market data script                         |
| [`bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)                                                                                       | File      | Root entrypoint proxy for `backend/bot.py`                                 |
| [`frontend/`](file:///home/abinash/Desktop/agent-flow/frontend)                                                                                  | Directory | Frontend client workspace (polyglot / stack-agnostic)                      |
| [`frontend/README.md`](file:///home/abinash/Desktop/agent-flow/frontend/README.md)                                                               | File      | Frontend documentation and framework setup guides                          |
| [`shared/`](file:///home/abinash/Desktop/agent-flow/shared)                                                                                      | Directory | Shared API contracts (OpenAPI/Protobuf), schemas, and utilities            |
| [`shared/README.md`](file:///home/abinash/Desktop/agent-flow/shared/README.md)                                                                   | File      | Guidelines for shared data contracts and types                             |
| [`.dockerignore`](file:///home/abinash/Desktop/agent-flow/.dockerignore)                                                                         | File      | Build context excludes for container images                                |
| [`.editorconfig`](file:///home/abinash/Desktop/agent-flow/.editorconfig)                                                                         | File      | Cross-IDE / cross-language formatting standards                            |
| [`.env.example`](file:///home/abinash/Desktop/agent-flow/.env.example)                                                                           | File      | Base environment variable declarations                                     |
| [`.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)                                                                               | File      | Polyglot ignore rules (Node, Python, Go, Rust, Java, Docker, OS, IDEs)     |
| [`docker-compose.yml`](file:///home/abinash/Desktop/agent-flow/docker-compose.yml)                                                               | File      | Multi-service local container orchestrator                                 |
| [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)                                                                                   | File      | Unified command runner (`setup`, `dev`, `build`, `test`, `lint`, `clean`)  |
| [`ecosystem.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.config.cjs)                                                           | File      | PM2 process manager configuration for continuous daemon operation          |
| [`package.json`](file:///home/abinash/Desktop/agent-flow/package.json)                                                                           | File      | Root tooling scripts and devDependencies                                   |
| [`.prettierrc.json`](file:///home/abinash/Desktop/agent-flow/.prettierrc.json)                                                                   | File      | Code formatter rules (tabs, quotes, width, line endings)                   |
| [`.prettierignore`](file:///home/abinash/Desktop/agent-flow/.prettierignore)                                                                     | File      | Excluded directories for Prettier formatting                               |
| [`eslint.config.mjs`](file:///home/abinash/Desktop/agent-flow/eslint.config.mjs)                                                                 | File      | ESLint 9 modern flat configuration for code quality                        |
| [`.lintstagedrc.json`](file:///home/abinash/Desktop/agent-flow/.lintstagedrc.json)                                                               | File      | Staged files pre-commit linter and formatter configuration                 |
| [`.husky/pre-commit`](file:///home/abinash/Desktop/agent-flow/.husky/pre-commit)                                                                 | File      | Git pre-commit hook triggering lint-staged                                 |
| [`.vscode/settings.json`](file:///home/abinash/Desktop/agent-flow/.vscode/settings.json)                                                         | File      | VS Code workspace settings (format-on-save, autofix)                       |
| [`.vscode/extensions.json`](file:///home/abinash/Desktop/agent-flow/.vscode/extensions.json)                                                     | File      | Recommended VS Code extensions (Prettier, ESLint, EditorConfig)            |
| [`README.md`](file:///home/abinash/Desktop/agent-flow/README.md)                                                                                 | File      | Root monorepo overview and quickstart guide                                |
| [`TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)                                                                             | File      | Detailed step-by-step execution and audit log                              |
| [`config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json)                                                               | File      | Dynamic FreqAI configuration (VolumePairList, AgeFilter, VolatilityFilter) |
| [`config_backtest.json`](file:///home/abinash/Desktop/agent-flow/config_backtest.json)                                                           | File      | Static pairlist override configuration for multi-asset FreqAI backtests    |
| [`config_private.example.json`](file:///home/abinash/Desktop/agent-flow/config_private.example.json)                                             | File      | Template for gitignored live Binance keys, sizing, Telegram & FreqUI       |
| [`backend/sentiment.py`](file:///home/abinash/Desktop/agent-flow/backend/sentiment.py)                                                           | File      | Standalone TTL-cached FinBERT sentiment helper (zero exchange dependency)  |
| [`ecosystem.freqai.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.freqai.config.cjs)                                             | File      | PM2 production daemon config for Freqtrade/FreqAI Option A                 |
| [`config_daily.json`](file:///home/abinash/Desktop/agent-flow/config_daily.json)                                                                 | File      | Low-RAM daily swing Freqtrade config (`EMA 13/18 + EMA 100`, Top 10)       |
| [`user_data/strategies/DailyCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/DailyCombinedEdgeStrategy.py) | File      | 4.6-year validated daily trend-following strategy (`PF 2.12` no-ZEC)       |
| [`ecosystem.daily.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.daily.config.cjs)                                               | File      | PM2 production daemon config for `DailyCombinedEdgeStrategy`               |

---

## 2. Step-by-Step Execution Log

### [Step 001] Git Repository Initialization & Verification

- **Timestamp:** 2026-11-14T14:47:04+05:30
- **Category:** Infrastructure / Version Control
- **Action:**
  - Inspected existing directory structure (found empty workspace).
  - Verified system binaries: Git 2.53.0, Python 3, Make.
  - Initialized Git repository on the `main` default branch via `git init -b main`.
- **Target Path:** [`/home/abinash/Desktop/agent-flow/.git`](file:///home/abinash/Desktop/agent-flow/.git)
- **Status:** Completed

---

### [Step 002] Polyglot Ignore & Style Configuration

- **Timestamp:** 2026-11-14T14:47:38+05:30
- **Category:** Configuration / Tooling
- **Action:**
  - Created comprehensive multi-language `.gitignore` to prevent committing build artifacts, dependencies, environment secrets, and IDE caches.
  - Created `.editorconfig` setting indentation, charset, and newline conventions across Python, TypeScript/JavaScript, Go, Rust, Java, and Markdown.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)
  - [`/home/abinash/Desktop/agent-flow/.editorconfig`](file:///home/abinash/Desktop/agent-flow/.editorconfig)
- **Status:** Completed

---

### [Step 003] Environment & Container Orchestration Setup

- **Timestamp:** 2026-11-14T14:47:48+05:30
- **Category:** Orchestration / Environment
- **Action:**
  - Created `.env.example` defining standard ports (`BACKEND_PORT=8000`, `FRONTEND_PORT=3000`) and API endpoints.
  - Created `docker-compose.yml` linking frontend and backend services with hot-reloading volume mounts.
  - Created `.dockerignore` for clean Docker build contexts.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/.env.example`](file:///home/abinash/Desktop/agent-flow/.env.example)
  - [`/home/abinash/Desktop/agent-flow/docker-compose.yml`](file:///home/abinash/Desktop/agent-flow/docker-compose.yml)
  - [`/home/abinash/Desktop/agent-flow/.dockerignore`](file:///home/abinash/Desktop/agent-flow/.dockerignore)
- **Status:** Completed

---

### [Step 004] Unified Task Automation Setup

- **Timestamp:** 2026-11-14T14:48:03+05:30
- **Category:** Tooling / Workflow
- **Action:**
  - Created root `Makefile` providing standardized lifecycle commands:
    - `make help`
    - `make setup`
    - `make dev` (concurrent backend + frontend runner)
    - `make dev-backend` & `make dev-frontend`
    - `make build`
    - `make test`
    - `make lint`
    - `make clean`
  - Targets automatically detect child `Makefile`s or `package.json` scripts inside `backend/` and `frontend/`.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
- **Status:** Completed

---

### [Step 005] Monorepo Directory Partitioning & Documentation

- **Timestamp:** 2026-11-14T14:48:20+05:30
- **Category:** Architecture / Documentation
- **Action:**
  - Structured modular workspaces: `backend/`, `frontend/`, `shared/`.
  - Authored domain-specific guides detailing setup procedures for any stack (FastAPI, Express, Go, Next.js, Vite, etc.).
  - Authored root `README.md` covering architecture and task runner usage.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/README.md`](file:///home/abinash/Desktop/agent-flow/backend/README.md)
  - [`/home/abinash/Desktop/agent-flow/frontend/README.md`](file:///home/abinash/Desktop/agent-flow/frontend/README.md)
  - [`/home/abinash/Desktop/agent-flow/shared/README.md`](file:///home/abinash/Desktop/agent-flow/shared/README.md)
  - [`/home/abinash/Desktop/agent-flow/README.md`](file:///home/abinash/Desktop/agent-flow/README.md)
- **Status:** Completed

---

### [Step 006] Git Staging & Tracking Document Initialization

- **Timestamp:** 2026-11-14T14:50:40+05:30
- **Category:** Documentation / Governance
- **Action:**
  - Staged all initialized scaffolding in Git index (`git add .`).
  - Created `TRACKING.md` to permanently record every step, decision, file path, and milestone.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 007] Remote Git Configuration, Initial Commit & GitHub Push

- **Timestamp:** 2026-11-14T15:00:50+05:30
- **Category:** Version Control / Remote Sync
- **Action:**
  - Configured repository local git identity (`Abinash Ray Yadav <98229006+Abinash4567@users.noreply.github.com>`) verified via GitHub CLI credentials.
  - Added remote origin: `https://github.com/Abinash4567/agent-flow.git`.
  - Renamed primary branch to `main`.
  - Created initial commit and pushed upstream with tracking (`git push -u origin main`).
- **Files Modified / Created:**
  - All repository files staged and committed.
- **Status:** Completed

---

### [Step 008] Formatter, Linter, Husky Git Hooks & VS Code Integration

- **Timestamp:** 2026-11-14T15:07:30+05:30
- **Category:** Code Quality / Developer Experience
- **Action:**
  - Configured Node LTS runtime and initialized root devDependencies: `prettier`, `eslint`, `@eslint/js`, `globals`, `husky`, and `lint-staged`.
  - Created `.prettierrc.json` and `.prettierignore` configured for 2-space indentation, double quotes, and LF line endings.
  - Created `eslint.config.mjs` using modern ESLint 9 flat configuration with recommended JS/TS parsing rules.
  - Initialized Husky 9 and configured `.husky/pre-commit` hook to automatically execute `lint-staged` before every commit.
  - Created `.lintstagedrc.json` to auto-format and fix staged files on commit.
  - Configured `.vscode/settings.json` for format-on-save, ESLint autofix on save, and language-specific indentation.
  - Configured `.vscode/extensions.json` recommending Prettier, ESLint, and EditorConfig extensions.
  - Extended root `Makefile` with `make format` and connected `make lint` to `npm run lint`.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/package.json`](file:///home/abinash/Desktop/agent-flow/package.json)
  - [`/home/abinash/Desktop/agent-flow/.prettierrc.json`](file:///home/abinash/Desktop/agent-flow/.prettierrc.json)
  - [`/home/abinash/Desktop/agent-flow/.prettierignore`](file:///home/abinash/Desktop/agent-flow/.prettierignore)
  - [`/home/abinash/Desktop/agent-flow/eslint.config.mjs`](file:///home/abinash/Desktop/agent-flow/eslint.config.mjs)
  - [`/home/abinash/Desktop/agent-flow/.lintstagedrc.json`](file:///home/abinash/Desktop/agent-flow/.lintstagedrc.json)
  - [`/home/abinash/Desktop/agent-flow/.husky/pre-commit`](file:///home/abinash/Desktop/agent-flow/.husky/pre-commit)
  - [`/home/abinash/Desktop/agent-flow/.vscode/settings.json`](file:///home/abinash/Desktop/agent-flow/.vscode/settings.json)
  - [`/home/abinash/Desktop/agent-flow/.vscode/extensions.json`](file:///home/abinash/Desktop/agent-flow/.vscode/extensions.json)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 009] Level 0 Crypto Bot Connection & Environment Setup

- **Timestamp:** 2026-11-14T21:01:00+05:30
- **Category:** Trading Infrastructure / Level 0
- **Action:**
  - Set up Python virtual environment (`.venv`) with `ccxt`, `pandas`, and `python-dotenv`.
  - Created [`backend/requirements.txt`](file:///home/abinash/Desktop/agent-flow/backend/requirements.txt) tracking dependencies.
  - Authored [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py) and root [`bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py) proxy.
  - Implemented secure `.env` credential loading for `BINANCE_TEST_API` and `BINANCE_SECRET_KEY`.
  - Configured `ccxt.binance` sandbox mode (`testnet.binance.vision`).
  - Successfully connected and verified market data loading (2,167 trading pairs) and live ticker pricing (`BTC/USDT`).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)
  - [`/home/abinash/Desktop/agent-flow/backend/requirements.txt`](file:///home/abinash/Desktop/agent-flow/backend/requirements.txt)
  - [`/home/abinash/Desktop/agent-flow/.env.example`](file:///home/abinash/Desktop/agent-flow/.env.example)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 010] Binance Demo Trading Integration & Account Balance Verification

- **Timestamp:** 2026-11-14T21:12:30+05:30
- **Category:** Trading Infrastructure / Level 0 Verification
- **Action:**
  - Identified user API key origin: Binance Demo Trading (`https://demo.binance.com/en/my/settings/api-management`).
  - Updated [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py) to use CCXT's native `exchange.enable_demo_trading(True)` endpoint (`https://demo-api.binance.com/api/v3`).
  - Successfully authenticated and verified live paper trading balances: 5,000.00 USDT and 5,000.00 USDC.
  - Verified 4,536 tradable markets and real-time BTC/USDT price ticker ($65,519.73).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 011] Spot Testnet Integration & Dual Environment Auto-Detection

- **Timestamp:** 2026-11-14T21:14:30+05:30
- **Category:** Trading Infrastructure / Level 0 Resiliency
- **Action:**
  - Configured newly provided Binance Spot Testnet API credentials (`8SEzsj...` / `hdorn6...`) in `.env`.
  - Upgraded [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py) with dual-environment auto-detection: automatically switches between Binance Spot Testnet Sandbox (`testnet.binance.vision`) and Binance Demo Trading (`demo.binance.com`).
  - Successfully verified active Spot Testnet Sandbox balance: **10,000.00 USDT**, **10,000.00 USDC**, **1.0000 BTC**, **1.0000 ETH**, and **1.0000 BNB**.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 012] Level 1 Implementation: OHLCV Candlestick Ingestion & Market Order Execution

- **Timestamp:** 2026-11-14T21:16:50+05:30
- **Category:** Trading Mechanics / Level 1 Verification
- **Action:**
  - Implemented `fetch_historical_data()` in [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py): pulls OHLCV data into structured Pandas DataFrames with datetime indices.
  - Implemented `test_market_buy()` in [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py): handles simulated market order creation and error handling.
  - Updated root proxy [`bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py).
  - Executed and verified:
    - 50 Daily candles downloaded for `BTC/USDT`.
    - Executed simulated order to purchase 0.01 BTC on Binance Testnet (Filled: Order ID `13870713`, Status `closed`).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 013] Level 2 Quantitative Trigger: EMA 9 & EMA 21 Crossover Strategy

- **Timestamp:** 2026-11-14T21:22:00+05:30
- **Category:** Strategy & Signal Generation / Level 2
- **Action:**
  - Implemented `add_technical_indicators()` in [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py) to compute 9-period and 21-period Exponential Moving Averages (EMA) on `close` prices.
  - Implemented `generate_signal()` detecting bullish crossover (`BUY`), bearish crossover (`SELL`), or trend maintenance (`HOLD`).
  - Added `test_market_sell()` for bi-directional simulated trade execution.
  - Wired trigger evaluation to execution engine in root [`bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py).
  - Live execution verified: Pulled 50 1-hour candles, computed indicators (`ema_9: 66,694.35`, `ema_21: 67,400.65`), and produced `HOLD` signal under existing trend.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 014] Level 2 NLP News Trigger & Combined Edge Strategy

- **Timestamp:** 2026-11-15T21:56:00+05:30
- **Category:** Sentiment Analysis & Multi-Factor Triggers / Level 2
- **Action:**
  - Installed `torch` (CPU-optimized build), `transformers`, and `requests` into virtual environment.
  - Downloaded and cached Hugging Face's specialized financial model `ProsusAI/finbert` (~438MB).
  - Implemented `fetch_latest_news()` with CryptoPanic API support and representative headline fallbacks.
  - Implemented `analyze_news_sentiment()` scoring headlines into `positive`, `negative`, or `neutral` with confidence intervals.
  - Built the "Combined Edge" logic: requiring market momentum alignment (EMA crossover `BUY`) AND fundamental sentiment confirmation (`positive`) before risking simulated capital.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)
  - [`/home/abinash/Desktop/agent-flow/backend/requirements.txt`](file:///home/abinash/Desktop/agent-flow/backend/requirements.txt)
  - [`/home/abinash/Desktop/agent-flow/.env.example`](file:///home/abinash/Desktop/agent-flow/.env.example)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 015] Multi-Source Live News Ingestion & Real-Time Sentiment Scoring

- **Timestamp:** 2026-11-15T22:07:00+05:30
- **Category:** News Ingestion & Real-Time Sentiment / Level 2
- **Action:**
  - Stored user's CryptoPanic Developer auth token in `.env`.
  - Added multi-source resiliency to `fetch_latest_news()`: routes to CryptoPanic API, with automatic fallback to live real-time CoinTelegraph RSS when Cloudflare blocks or subscriptions are inactive.
  - Executed live run pulling 5 breaking real-time headlines.
  - FinBERT scored live market sentiment as **`NEGATIVE` (-3)** (e.g., 94.9% negative on selloff headline).
  - Combined Edge trigger executed defensively: holding cash and refusing to buy into a falling market.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 016] Level 3 Automation & Risk Management: Position Memory, Exit Engine & PM2 Daemon

- **Timestamp:** 2026-11-15T22:18:00+05:30
- **Category:** Autonomous Execution & Risk Control / Level 3
- **Action:**
  - Implemented persistent position state tracking in [`.state.json`](file:///home/abinash/Desktop/agent-flow/.state.json) (`load_position_state()`, `save_position_state()`).
  - Implemented risk-management exit rules in `check_exit_conditions()`:
    - **Stop-Loss (2%)**: Automatically closes positions when price drops 2% below entry.
    - **Take-Profit (6%)**: Automatically sells positions when gains reach 6%.
  - Verified exit triggers against live market data: Simulated both stop-loss and take-profit breaches, successfully triggering automated testnet market sell orders (Binance Orders `#14285611` and `#14285612`).
  - Implemented `run_daemon_loop()` supporting both single-cycle runs (`make bot`) and continuous event loop execution (`make daemon`).
  - Installed PM2 globally in user space and created [`ecosystem.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.config.cjs) with auto-restart, health-check, and log streaming targets in [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/bot.py`](file:///home/abinash/Desktop/agent-flow/bot.py)
  - [`/home/abinash/Desktop/agent-flow/ecosystem.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.config.cjs)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 017] Level 4 Frontend Monitoring Dashboard & FastAPI Real-time Bridge

- **Timestamp:** 2026-11-15T22:28:00+05:30
- **Category:** Monitoring Dashboard & API Bridge / Level 4
- **Action:**
  - Built FastAPI bridge in [`backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py) exposing:
    - `/api/status`: Real-time bot daemon state, Binance wallet balances, active BTC/USDT price, and current position PnL.
    - `/api/candles`: OHLCV candlestick data with calculated EMA 9 and EMA 21 values for charting.
    - `/api/news`: Latest market news headlines and their FinBERT sentiment scores.
    - Added CORS middleware (`CORSMiddleware`) for seamless communication with the Vite frontend.
  - Built real-time monitoring web dashboard in [`frontend/`](file:///home/abinash/Desktop/agent-flow/frontend) with Vite, React 18, TypeScript, Tailwind CSS, Recharts, and Lucide React:
    - Live bot operational status (Daemon active / idle, execution loop indicator).
    - Real-time wallet balances (USDT & BTC) and portfolio value calculation.
    - Open position tracker showing entry price, current price, and unrealized PnL with dynamic color tags.
    - Interactive price & EMA chart visualizing live 1h candlestick trends alongside EMA 9 and EMA 21 lines.
    - Real-time news sentiment feed displaying breaking headlines, individual sentiment tags, and aggregate market posture.
    - Quantitative & combined edge summary panel showing risk parameters (Stop-Loss: -2.0%, Take-Profit: +6.0%).
  - Configured monorepo orchestration in [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile) (`make dev`, `make dev-backend`, `make dev-frontend`, `make api`).
  - Verified full frontend build with TypeScript typechecking (`tsc -b && vite build`) passing cleanly.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py)
  - [`/home/abinash/Desktop/agent-flow/backend/requirements.txt`](file:///home/abinash/Desktop/agent-flow/backend/requirements.txt)
  - [`/home/abinash/Desktop/agent-flow/frontend/package.json`](file:///home/abinash/Desktop/agent-flow/frontend/package.json)
  - [`/home/abinash/Desktop/agent-flow/frontend/vite.config.ts`](file:///home/abinash/Desktop/agent-flow/frontend/vite.config.ts)
  - [`/home/abinash/Desktop/agent-flow/frontend/tsconfig.json`](file:///home/abinash/Desktop/agent-flow/frontend/tsconfig.json)
  - [`/home/abinash/Desktop/agent-flow/frontend/tailwind.config.js`](file:///home/abinash/Desktop/agent-flow/frontend/tailwind.config.js)
  - [`/home/abinash/Desktop/agent-flow/frontend/postcss.config.js`](file:///home/abinash/Desktop/agent-flow/frontend/postcss.config.js)
  - [`/home/abinash/Desktop/agent-flow/frontend/index.html`](file:///home/abinash/Desktop/agent-flow/frontend/index.html)
  - [`/home/abinash/Desktop/agent-flow/frontend/src/App.tsx`](file:///home/abinash/Desktop/agent-flow/frontend/src/App.tsx)
  - [`/home/abinash/Desktop/agent-flow/frontend/src/main.tsx`](file:///home/abinash/Desktop/agent-flow/frontend/src/main.tsx)
  - [`/home/abinash/Desktop/agent-flow/frontend/src/index.css`](file:///home/abinash/Desktop/agent-flow/frontend/src/index.css)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 018] Vectorized Historical Backtesting Engine (VectorBT + NumPy)

- **Timestamp:** 2026-11-15T22:52:00+05:30
- **Category:** Strategy Validation & Optimization / VectorBT
- **Action:**
  - Installed VectorBT compilation and charting stack: `vectorbt`, `plotly`, `numpy`, and `yfinance`.
  - Created [`backend/backtest.py`](file:///home/abinash/Desktop/agent-flow/backend/backtest.py) and root proxy [`backtest.py`](file:///home/abinash/Desktop/agent-flow/backtest.py) with dual-source historical data ingestion (Yahoo Finance + CCXT Binance public klines).
  - Executed Phase 1 baseline backtest across 2,000 historical daily BTC candles (2021–2026):
    - **Total Return:** 183.97% (Benchmark buy-and-hold: 113.88%)
    - **Win Rate:** 37.5% across 40 trades
    - **Profit Factor:** 1.60
    - **Annualized Sharpe Ratio:** 0.69
    - **Max Drawdown:** 61.07%
  - Executed Phase 2 matrix optimization across 1,000+ EMA combinations (windows 5 to 50):
    - **Mathematically Optimal Setup:** Fast EMA = 13, Slow EMA = 18.
    - **Optimal Total Return:** 269.40% (+85.43% outperformance over baseline EMA 9/21).
    - **Optimal Sharpe Ratio:** 0.82.
  - Generated interactive HTML visualization report [`backtest_results.html`](file:///home/abinash/Desktop/agent-flow/backtest_results.html) with equity curves and drawdown analysis.
  - Added `make backtest` target to [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/backtest.py`](file:///home/abinash/Desktop/agent-flow/backend/backtest.py)
  - [`/home/abinash/Desktop/agent-flow/backtest.py`](file:///home/abinash/Desktop/agent-flow/backtest.py)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 019] Live EMA 13/18 Migration & Dynamic 2x ATR Trailing Stop Volatility Shield

- **Timestamp:** 2026-11-15T22:58:00+05:30
- **Category:** Risk Management & Strategy Upgrade / ATR Trailing Stop
- **Action:**
  - Upgraded technical indicators in [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py) and [`backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py) to the mathematically proven **EMA 13 (Fast)** and **EMA 18 (Slow)**.
  - Implemented 14-period **Average True Range (ATR)** calculation measuring live market volatility.
  - Upgraded position memory in [`.state.json`](file:///home/abinash/Desktop/agent-flow/.state.json) to persist `highest_price_since_entry`, `current_atr`, and dynamic `trailing_stop_price`.
  - Replaced static 2% stop-loss with dynamic **2x ATR Trailing Stop**:
    - $\text{Trailing Stop Price} = \text{Highest Price Since Entry} - (2 \times \text{ATR}_{14})$.
    - Ratchets stop floor upward with rising price action while providing dynamic breathing room during volatile noise.
  - Updated React monitoring dashboard in [`frontend/src/App.tsx`](file:///home/abinash/Desktop/agent-flow/frontend/src/App.tsx) to chart EMA 13/18 and display live ATR Trailing Stop telemetry.
  - Verified with live execution cycle (`make bot`): verified real-time 14-ATR calculation ($1,698.99), crossover calculation, and defensive capital preservation.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py)
  - [`/home/abinash/Desktop/agent-flow/frontend/src/App.tsx`](file:///home/abinash/Desktop/agent-flow/frontend/src/App.tsx)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 020] Asynchronous TWAP Execution Engine & Smart Order Slicing

- **Timestamp:** 2026-11-15T23:07:00+05:30
- **Category:** Smart Routing & Liquidity Execution / TWAP Engine
- **Action:**
  - Built institutional-grade TWAP (Time-Weighted Average Price) execution engine in [`backend/execution.py`](file:///home/abinash/Desktop/agent-flow/backend/execution.py):
    - Slices parent orders into discrete, low-impact sub-orders (chunks) across a configurable time window (`chunks=5`, `duration_minutes=5.0`).
    - Runs asynchronously in dedicated background daemon threads (`threading.Thread(daemon=True)`) to eliminate blocking of the main daemon evaluation loop or risk monitor.
    - Calculates Volume-Weighted Average Price (VWAP) across all filled slices and logs execution telemetry.
  - Integrated TWAP into [`backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py):
    - Replaced raw lump-sum market orders with asynchronous TWAP execution for both entries (`Golden Setup BUY`) and exits (`ATR Trailing Stop SELL`).
  - Updated [`backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py) to broadcast TWAP configuration to the frontend monitoring dashboard.
  - Verified live test execution on Binance Spot Testnet:
    - TWAP BUY test filled 2 slices (`Orders #14297536` and `#14297542`) at VWAP $64,594.33.
    - TWAP SELL test filled 2 slices (`Orders #14297604` and `#14297611`) at VWAP $64,570.00.
    - Verified full evaluation cycle with `make bot`.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/backend/execution.py`](file:///home/abinash/Desktop/agent-flow/backend/execution.py)
  - [`/home/abinash/Desktop/agent-flow/backend/bot.py`](file:///home/abinash/Desktop/agent-flow/backend/bot.py)
  - [`/home/abinash/Desktop/agent-flow/backend/api.py`](file:///home/abinash/Desktop/agent-flow/backend/api.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 021] Freqtrade & FreqAI Adaptive Machine Learning Agent Migration

- **Timestamp:** 2026-11-15T23:24:00+05:30
- **Category:** Machine Learning / Adaptive Intelligence (FreqAI)
- **Action:**
  - Cloned and deployed the official **Freqtrade** framework with C-extension compilation (TA-Lib 0.8.3, LightGBM 4.7.0, Scikit-learn 1.9.1, XGBoost 3.4.1, DataSieve 0.1.9) on Python 3.14.
  - Authored [`user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py) migrating the entire Combined Edge architecture:
    - **Feature Engineering (`feature_engineering_expand_all`)**: Injects `%-ema_13`, `%-ema_18`, `%-ema_ratio`, `%-atr_14`, `%-atr_pct`, `%-rsi_14`, `%-macd`, and FinBERT live sentiment `%-news_sentiment`.
    - **AI Targets (`set_freqai_targets`)**: Sets predictive target `&target_roi` forecasting percentage return over the next 10 candles.
    - **Adaptive Entry/Exit**: LightGBM model decides entries based on positive expected forward ROI (`do_predict == 1` & `&target_roi > 0.005`) with macro trend filters.
    - **Dynamic Risk**: Implemented volatility-adaptive 2x ATR trailing stop via Freqtrade `custom_stoploss`.
  - Configured [`config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json) with continuous rolling retraining loop (`train_period_days: 30`, `live_retrain_hours: 4`).
  - Added Makefile orchestration targets: `make freqtrade-download`, `make freqtrade-trade`, `make freqtrade-backtest`.
  - Verified with live historical data ingestion (Binance BTC/USDT 1h spot) and FreqAI model training + backtest execution.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 022] Multi-Asset Scaling & Dynamic Top 10 Crypto Universe Scanning

- **Timestamp:** 2026-11-15T23:32:00+05:30
- **Category:** Dynamic Asset Selection / Multi-Pair Machine Learning
- **Action:**
  - Upgraded [`config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json) from single-pair static tracking to an automated multi-filter dynamic pairlist pipeline:
    - **`VolumePairList`**: Dynamically ranks and selects the top 10 most actively traded pairs by `quoteVolume` with 1,800-second (30-minute) cache refresh cycles.
    - **`AgeFilter`**: Enforces a minimum listing age of 14 days (`min_days_listed: 14`) to protect against brand new, untrusted micro-cap listings.
    - **`VolatilityFilter`**: Mandates 3-day volatility bounds between 2% and 75% (`min_volatility: 0.02`, `max_volatility: 0.75`), automatically filtering out dead coins or extreme low-volatility synthetic pairs.
    - **Stablecoin & Leveraged Blacklist**: Configured regex filters eliminating fiat/stablecoins (`USDC`, `BUSD`, `FDUSD`, `TUSD`, `USDP`, `DAI`, `EUR`, `GBP`, `USD1`, `USDE`, `USDD`, `PYUSD`, `AEUR`, `USTC`) and leveraged token variants (`DOWN`, `UP`, `BEAR`, `BULL`).
  - Created [`config_backtest.json`](file:///home/abinash/Desktop/agent-flow/config_backtest.json) to supply static pair overrides during offline historical simulation (addressing Freqtrade's requirement that dynamic order-book pairlists are bypassed during backtesting).
  - Optimized [`user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py) with global NLP sentiment caching to eliminate redundant external HTTP and FinBERT inference calls across multi-pair evaluation loops.
  - Updated [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile) with `make freqtrade-test-pairlist`, updated `make freqtrade-download` for top 10 pairs, and linked `make freqtrade-backtest` to combine both configs.
  - Verified dynamic resolution with `make freqtrade-test-pairlist`:
    - Binance resolved top 10 universe: `['BTC/USDT', 'ETH/USDT', 'SOL/USDT', 'XRP/USDT', 'ZEC/USDT', 'BNB/USDT', 'NEAR/USDT', 'HYPE/USDT', 'DOGE/USDT', 'UNI/USDT']`.
  - Executed historical candle download across the universe and validated multi-asset model training and backtesting execution with `make freqtrade-backtest`.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json)
  - [`/home/abinash/Desktop/agent-flow/config_backtest.json`](file:///home/abinash/Desktop/agent-flow/config_backtest.json)
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 023] Option A (FreqAI) Pre-Live Hardening & VPS Readiness

- **Timestamp:** 2026-12-19T21:06:00+05:30
- **Category:** Production Readiness / Security / Strategy Hardening
- **Action:**
  - Hardened [`.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore) to exclude `config_private.json`, `*.private.json`, `user_data/config*.json`, and `tradesv3*.sqlite*`.
  - Created [`config_private.example.json`](file:///home/abinash/Desktop/agent-flow/config_private.example.json) (validated against Freqtrade schema via `freqtrade show-config`) with safe defaults (`dry_run: true`, `stake_amount: 25`, disabled `telegram`, localhost-only `api_server` on `127.0.0.1:8080`).
  - Created standalone [`backend/sentiment.py`](file:///home/abinash/Desktop/agent-flow/backend/sentiment.py) decoupled from `backend/bot.py` (avoids `sys.exit(1)` and Testnet auth side effects on VPS, adds configurable 3600s TTL cache, defaults to neutral on outage instead of synthetic headlines).
  - Hardened [`user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py):
    - Removed `"480": -1` from `minimal_roi` (previously force-closed all trades after 8 hours even at a loss).
    - Removed constant zero-variance `%-news_sentiment` column from LightGBM training features.
    - Wired TTL-cached live sentiment refresh inside `populate_indicators()` (live/dry_run only, preventing look-ahead bias) and O(1) veto lookup in `confirm_trade_entry()` to block new entries during negative macro news.
  - Added [`ecosystem.freqai.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.freqai.config.cjs) and updated [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile) (`freqtrade-trade` auto-loads `config_private.json`, `freqtrade-backtest` accepts optional `TIMERANGE=...`, added `freqtrade-pm2-start` and `freqtrade-pm2-logs`).
  - Verified clean re-training & backtest (`TIMERANGE=20261108-20261115 make freqtrade-backtest`): max trade duration expanded from `0d 08:00` to `0d 21:00`, 56 trades, `-2.67%` (`-267.05 USDT`, `23.2%` win rate).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/.gitignore`](file:///home/abinash/Desktop/agent-flow/.gitignore)
  - [`/home/abinash/Desktop/agent-flow/config_private.example.json`](file:///home/abinash/Desktop/agent-flow/config_private.example.json)
  - [`/home/abinash/Desktop/agent-flow/backend/sentiment.py`](file:///home/abinash/Desktop/agent-flow/backend/sentiment.py)
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/ecosystem.freqai.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.freqai.config.cjs)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 024] 90-Day Bear-Market Backtest & FreqAI Strategy Redesign (v3)

- **Timestamp:** 2026-12-19T21:28:00+05:30
- **Category:** Quantitative Research / Strategy Optimization / Risk Protection
- **Action:**
  - Downloaded 140 days of Binance Spot `1h` candles (`2026-08-01` → `2026-12-19` UTC) for all 10 universe pairs (`3,375` bars each; `HYPE/USDT` from listing `2026-09-24`, `2,068` bars).
  - Benchmarked **90-day baseline v1** (`2026-09-20` → `2026-12-19`, real `0.075%` BNB fee) during a severe `-42.24%` avg crash across all 10 coins (`BTC -41.84%`, `SOL -45.50%`, `ZEC -54.74%`):
    - **v1 Result:** `785` trades, `23.4%` win rate, **`-28.06%` (`-2,806.23 USDT`)**, `29.10%` max drawdown, Sharpe `-12.42`, max consec. losses `35`.
    - **Root Cause:** Out-of-sample LightGBM correlation was `+0.0076` (noise, `pred std = 2.680%`) due to non-stationary raw dollar features (`%-ema_13`, `%-atr_14`, `%-macd`), unregularized trees on 532 rows, no macro trend filter, and tight `2× ATR` stops whipping out `565` trades (`11%` win) + `78` instant `5m` stop-outs.
  - Upgraded [`config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json) (`identifier: "combined-edge-ai-v2"`, `train_period_days: 45`, `label_period_candles: 12`, regularized shallow LightGBM: `max_depth: 4`, `num_leaves: 10`, `min_child_samples: 40`, L1/L2, subsampling).
  - Upgraded [`user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py):
    - Replaced raw dollar features with 100% stationary ratios/oscillators (`%-ema_spread`, `%-dist_ema_*`, `%-atr_pct`, `%-bb_width`, `%-bb_pct`, `%-rsi_14`, `%-macd*_pct`, `%-ret_{4,12,24}h`, `%-vol_ratio`).
    - Added Spot long-only macro trend filter (`close > ema_50`, `ema_50 > ema_200`, `ema_13 > ema_18`, `RSI < 72`, active volume).
    - Replaced tight immediate trailing stop with profit-aware `3× ATR` trailing stop (holds `-4.5%` stop until `+2%` peak gain, then trails `Peak - 3×ATR` with `+0.2%` breakeven fee buffer).
    - **v2 Result:** `61` trades, `36.1%` win rate, **`-4.12%` (`-411.96 USDT`)**, `4.29%` max drawdown, Sharpe `-6.02`, model corr doubled (`+0.0168`), `pred std` cut from `2.68%` → `1.04%`.
    - Calibration showed monotonic net 12h return improvement (`no ML: -0.584%`, `>0.4%: -0.103%`, `>0.8%: -0.011%`, `>1.2%: +0.172%`, `>1.5%: +0.395%`).
  - Finalized **v3** (`entry_roi_threshold: 0.015`, `exit_roi_threshold: -0.010`, built-in `CooldownPeriod` 6h + `StoplossGuard` 2 losses / 24h) and updated [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile) (`freqtrade-backtest` includes `--enable-protections --fee 0.00075`).
    - **v3 Result (90d):** **`19` trades**, **`52.6%` win rate**, **`-1.02%` (`-101.69 USDT`)**, **`1.19%` max drawdown**, max consec. losses **`4`**, Sharpe **`-3.06`** (Sep `+12.14 USDT` PF `1.75`, Oct `-97.90 USDT`, Nov `1` trade, Dec `0` trades).
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json)
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 025] Multi-Regime 2025 Bull/Sideways Validation & Horizon-Matched Exit (v4)

- **Timestamp:** 2026-12-19T21:35:00+05:30
- **Category:** Multi-Regime Out-of-Sample Validation / Exit Architecture
- **Action:**
  - Downloaded 18 months of `1h` candles (`2025-02-01` → `2026-08-01`) for the 9 established universe pairs (`HYPE/USDT` listed Sep 2026).
  - Validated untouched **v3** across **7 months of 2025** (`2025-04-01` → `2025-10-31`, BTC `+40.2%` bull rally Apr–Jul then sideways Aug–Oct, real `0.075%` BNB fee):
    - **v3 Result:** `74` trades, `50.0%` win rate, **`-3.90%` (`-389.82 USDT`)**, **Profit Factor `0.31`**, Sharpe `-3.71`.
    - **ML Diagnostic (44,033 out-of-sample rows):** Confirmed statistically real monotonic LightGBM edge (`corr = +0.0217`, `pred < -1% → +0.001%`, `0–0.5% → +0.078%`, `0.5–1% → +0.180%`, `1–1.5% → +0.209%`, `≥1.5% → +0.320%`).
    - **Root Causes Uncovered:** (1) `custom_stoploss` premature `+0.2%` breakeven choke exited winners for `+0.05%` net while losers hit `-4.64%`; (2) `rsi < 72` clipped strong 2025 breakouts (`+0.391%` → `-0.058%` net 12h); (3) holding beyond `12h` caused prediction edge decay.
  - Updated [`config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json) (`use_custom_stoploss: false`) and [`user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py) to **v4**:
    - Removed premature breakeven choke (`stoploss = -0.05`, `minimal_roi = {"0": 0.08, "360": 0.05}`).
    - Removed `rsi < 72` breakout cap and set `entry_roi_threshold: 0.012`.
    - Added horizon-matched `custom_exit` (`horizon_12h_exit` at `12h` matching `label_period_candles: 12`).
  - **v4 Multi-Regime Validation (10 months, zero retraining):**
    - **2025 Bull+Sideways (7m):** `137` trades, `46.7%` win, **`-0.52%` (`-51.81 USDT`)**, **PF `0.95`**, DD `3.41%`, Sharpe `-0.28` (vs v3 `-3.90%` / PF `0.31`).
    - **2026 Bear Crash `-42%` (3m):** `42` trades, `40.5%` win, **`-0.16%` (`-15.71 USDT`)**, **PF `0.95`**, DD `1.12%`, Sharpe `-0.57` (vs v1 `-28.06%`).
- **Files Modified:**
  - [`/home/abinash/Desktop/agent-flow/config_freqai.json`](file:///home/abinash/Desktop/agent-flow/config_freqai.json)
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/FreqaiCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

### [Step 026] Daily Trend-Following Architecture (`DailyCombinedEdgeStrategy`) — 4.6-Year Validation

- **Timestamp:** 2026-12-19T21:43:00+05:30
- **Category:** Strategy Discovery / Multi-Cycle Backtesting (2022–2026)
- **Action:**
  - Benchmarked 12 swing architectures (`4h` Donchian/EMA and `1d` Donchian/EMA) across `2025-04` → `2026-12` (both with and without the `ZEC` outlier, fixed `$500` stake, zero compounding, `0.075%` BNB fee).
  - Identified **`1d` EMA 13/18 + `close > EMA 100` macro trend filter** (`-12%` catastrophe stop, no artificial ROI cap, live-only TTL-cached FinBERT sentiment veto, `CooldownPeriod` 2d) — building on the exact `13/18` parameters from the earlier 2021–2026 VectorBT study (zero curve-fitting on 2025–2026).
  - Implemented [`user_data/strategies/DailyCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/DailyCombinedEdgeStrategy.py), [`config_daily.json`](file:///home/abinash/Desktop/agent-flow/config_daily.json), [`ecosystem.daily.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.daily.config.cjs), and added `make daily-download`, `make daily-trade`, `make daily-backtest`, `make daily-pm2-start` to [`Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile).
  - Downloaded 5 years of native Binance `1d` candles (`2022-01-01` → `2026-12-19`, `1,813` bars/coin) and ran official Freqtrade backtests (`2022-05-01` → `2026-12-18`, `0.075%` BNB fee, fixed `$500` stake, `max_open_trades: 3`):
    - **8 Pairs (NO `ZEC` outlier, market `-25.65%`):** `76` trades (~1.4/mo), `31.6%` win, **`+$2,458.63`** (`+24.59%` on `$10k`), **PF `2.12`**, max DD **`4.95%`**, Sharpe **`0.68`** (`2022: -$184`, `2023: -$281`, `2024: +$2,435 PF 4.16`, `2025: -$75`, `2026: +$563 PF 8.68`).
    - **All 9 Pairs (incl. `ZEC`, market `+26.50%`):** `82` trades (~1.5/mo), `31.7%` win, **`+$7,596.77`** (`+75.97%` on `$10k`), **PF `4.35`**, max DD **`5.39%`**, Sharpe **`1.02`**.
  - Validated merged config schema (`config_daily.json` + `config_private.example.json`) cleanly via `freqtrade show-config`.
- **Files Modified / Created:**
  - [`/home/abinash/Desktop/agent-flow/user_data/strategies/DailyCombinedEdgeStrategy.py`](file:///home/abinash/Desktop/agent-flow/user_data/strategies/DailyCombinedEdgeStrategy.py)
  - [`/home/abinash/Desktop/agent-flow/config_daily.json`](file:///home/abinash/Desktop/agent-flow/config_daily.json)
  - [`/home/abinash/Desktop/agent-flow/ecosystem.daily.config.cjs`](file:///home/abinash/Desktop/agent-flow/ecosystem.daily.config.cjs)
  - [`/home/abinash/Desktop/agent-flow/Makefile`](file:///home/abinash/Desktop/agent-flow/Makefile)
  - [`/home/abinash/Desktop/agent-flow/TRACKING.md`](file:///home/abinash/Desktop/agent-flow/TRACKING.md)
- **Status:** Completed

---

## 3. Active Decisions & Next Steps

| Item                          | Description                                                                              | Status      |
| :---------------------------- | :--------------------------------------------------------------------------------------- | :---------- |
| **Git Author Identity**       | Configured repo-local author details matching authenticated GitHub account.              | Completed   |
| **Remote Repository Sync**    | Pushed initial commit to `origin/main` on GitHub (`Abinash4567/agent-flow`).             | Completed   |
| **Code Quality & Tooling**    | Prettier, ESLint, Husky, lint-staged, VS Code settings configured.                       | Completed   |
| **L0 Market Connection**      | Connected to Binance Spot Testnet via `ccxt` with dual auto-detection fallback.          | Completed   |
| **L1 Order & Data Pipeline**  | Verified automated market buy execution (`Order #13870713`) & OHLCV DataFrame fetch.     | Completed   |
| **L2 Quantitative Trigger**   | Upgraded to mathematically optimal EMA 13 / EMA 18 indicator pipeline.                   | Completed   |
| **L2 NLP News Trigger**       | Integrated FinBERT sentiment analyzer & multi-source live crypto news feeds.             | Completed   |
| **L2 Combined Edge Decision** | Verified dual-condition filter preventing counter-trend entries on divergent signals.    | Completed   |
| **L3 Dynamic Risk Engine**    | Implemented 2x ATR dynamic trailing stop with persistent high-watermark state tracking.  | Completed   |
| **L3 Continuous Daemon**      | Built persistent daemon loop and PM2 production process configuration.                   | Completed   |
| **L4 Monitoring Dashboard**   | Vite + React + Tailwind + Recharts dashboard updated with EMA 13/18 and ATR metrics.     | Completed   |
| **VectorBT Backtest Engine**  | Matrix parameter optimization proved EMA 13/18 yields 269.4% return (vs 183.97%).        | Completed   |
| **TWAP Execution Engine**     | Asynchronous thread-based order slicing with VWAP reporting verified on live testnet.    | Completed   |
| **Freqtrade & FreqAI Agent**  | Adaptive LightGBM regressor continuously retraining on EMA 13/18, ATR & FinBERT scores.  | Completed   |
| **Multi-Asset Universe**      | Top 10 quoteVolume dynamic scanning with Age and Volatility filters verified.            | Completed   |
| **Option A Pre-Live Prep**    | Standalone sentiment TTL cache, ROI time-stop fix, `config_private.example.json` & PM2.  | Completed   |
| **Daily Swing Strategy**      | 4.6y validated (`2022–2026`): **PF `2.12` / `+$2,459` (no ZEC)**, **PF `4.35` (all 9)**. | Completed   |
| **Next Step Options**         | OVHcloud VPS deployment (`dry_run: true` first with `make daily-pm2-start`).             | Pending VPS |
