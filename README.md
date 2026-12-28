# AI Robo-Advisor & ML Algorithmic Trading System

https://build-ai-with-aws-2v26saydibpkeezryqmlpx.streamlit.app/

A local-first equity research, portfolio optimization, and paper-trading dashboard built for analyzing 50 large-cap U.S. stocks. It pairs historical price action and company fundamentals with machine-learning classification, mean-variance portfolio optimization, walk-forward backtesting, and simulated order execution.

## Workspace views

| View | Description |
| --- | --- |
| Allocation | Configure capital, risk profile, position cap, signal threshold, and prediction horizon. Review deployed capital, sector allocation donut, top positions, filterable holdings schedule, CSV export, and paper-trade execution. |
| Signal Desk | Inspect the cross-sectional ML signal mix (`BUY` / `HOLD` / `SELL`), upward probability distribution against the active threshold, top bullish and cautious picks, and an equity spotlight with fundamental ratios. |
| Model Lab | Compare Logistic Regression, Random Forest, HistGradientBoosting, and an MLP neural network on a time-ordered holdout set across ROC AUC, accuracy, precision, recall, F1 score, and signal Sharpe. |
| Backtest | Track cumulative equity curves and peak-to-trough drawdowns for the ML-optimized strategy against equal-weight top-50 and 20-day momentum benchmarks. |
| Advisor | Ask natural-language questions about allocations, trading signals, model scores, backtest performance, or company fundamentals with one-click starter prompts. |
| Serverless | Test the local AWS Lambda handler using preset or custom JSON event payloads. |

## Quick start

Requires Python 3.11 or later. From the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment:

- PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS / Linux: `source .venv/bin/activate`

Install dependencies and launch the dashboard:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501). The initial model fit can take a few minutes. Each browser session keeps its own trained models and paper-trade ledger. Changing the prediction horizon triggers a fresh fit.

By default, the dashboard loads the bundled CSV datasets and requires no API keys or cloud credentials. To pull updated market data, expand **Data & integrations** in the sidebar and click **Refresh data & retrain**. If Yahoo Finance is unreachable, the loader automatically falls back to simulated market data. The active data source is shown in the header strip.

## Command line & tests

```bash
python cli.py --capital 100000 --risk moderate --chat
python -m unittest discover -s tests -v
```

Pass `--execute` to simulate paper-trading orders from the CLI, or `--ask-keys` to enter optional cloud/API credentials interactively.

For cloud deployment instructions covering AWS Lambda and Lex, Google Cloud Functions and Dialogflow, and Azure Functions, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md). Use [.env.example](.env.example) as a template for optional environment variables.

## Project structure

| Path | Contents |
| --- | --- |
| [app.py](app.py) | Streamlit dashboard for the AI Robo-Advisor & ML Algorithmic Trading System |
| [.streamlit/config.toml](.streamlit/config.toml) | Light editorial theme configuration |
| [cli.py](cli.py) | Command-line workflow and interactive advisor |
| [src/](src/) | Data loading, feature engineering, ML models, optimizer, backtester, and advisor engine |
| [data/](data/) | Bundled OHLCV history and company fundamentals |
| [notebooks/](notebooks/) | Research notebook |
| [outputs/](outputs/) | Generated plots and visual reports |
| [cloud/](cloud/) | Serverless handlers and bot intent definitions |
| [tests/](tests/) | Automated unit and integration tests |

This project is designed solely for quantitative research and paper trading. Model predictions depend on input data and parameters, and backtest figures reflect historical simulation rather than live returns.
