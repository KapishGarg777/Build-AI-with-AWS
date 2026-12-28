"""AI Robo-Advisor & ML Algorithmic Trading System — Interactive Dashboard."""

from __future__ import annotations

import html
import json
from dataclasses import replace

import altair as alt
import pandas as pd
import streamlit as st

from cloud.aws_lambda.lambda_function import lambda_handler
from src.chatbot import FinancialAdvisorChatbot
from src.config import CloudConfig
from src.trading_bot import RoboAdvisorBot

# Editorial broadsheet palette
INK = "#1C1A17"
MUTED = "#6A6258"
PAPER = "#F6F3EE"
SURFACE = "#FFFFFF"
RULE = "#DED7CC"
SIENNA = "#B84A27"
SLATE_TEAL = "#2C5F6E"
BRONZE = "#8C7A5B"
FOREST = "#2E6F40"
CRIMSON = "#B83B3B"
AMBER = "#B67D24"

st.set_page_config(
    page_title="AI Robo-Advisor & ML Trading System",
    page_icon="▲",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    f"""
<style>
.block-container {{
    max-width: 90rem;
    padding-top: 1.75rem;
    padding-bottom: 3rem;
}}
[data-testid="stSidebar"] {{
    background-color: {SURFACE};
    border-right: 1px solid {RULE};
}}
[data-testid="stSidebar"] h2 {{
    font-family: Georgia, "Times New Roman", serif;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: {INK};
}}
.ks-masthead {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-end;
    gap: 1.25rem;
    padding: 0 0 1.25rem 0;
    margin-bottom: 1.25rem;
    border-bottom: 2px solid {INK};
}}
.ks-brand-row {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 0.35rem;
}}
.ks-mark {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 1.55rem;
    height: 1.55rem;
    background: {SIENNA};
    color: #FFFFFF;
    font-size: 0.72rem;
    font-weight: 700;
    border-radius: 3px;
}}
.ks-wordmark {{
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.2em;
    color: {SIENNA};
    text-transform: uppercase;
}}
.ks-title {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: clamp(1.6rem, 2.7vw, 2.15rem);
    font-weight: 600;
    line-height: 1.12;
    letter-spacing: -0.02em;
    color: {INK};
    margin: 0;
}}
.ks-subtitle {{
    font-size: 0.96rem;
    color: {MUTED};
    margin: 0.35rem 0 0 0;
}}
.ks-status-strip {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
}}
.ks-chip {{
    background: {SURFACE};
    border: 1px solid {RULE};
    border-radius: 4px;
    padding: 0.38rem 0.7rem;
    display: flex;
    flex-direction: column;
    min-width: 6.5rem;
}}
.ks-chip-label {{
    font-size: 0.64rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: {MUTED};
    font-weight: 600;
}}
.ks-chip-value {{
    font-size: 0.82rem;
    font-weight: 650;
    color: {INK};
    white-space: nowrap;
}}
.ks-lead-card {{
    background: {INK};
    color: #F6F3EE;
    border-radius: 8px;
    padding: 1.1rem 1.25rem;
    height: 100%;
    box-sizing: border-box;
}}
.ks-lead-label {{
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: #C9C0B3;
    font-weight: 600;
}}
.ks-lead-value {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: clamp(1.7rem, 2.6vw, 2.25rem);
    line-height: 1.15;
    margin: 0.25rem 0 0.55rem 0;
    color: #FFFFFF;
}}
.ks-bar-track {{
    width: 100%;
    height: 6px;
    background: #3A352F;
    border-radius: 99px;
    overflow: hidden;
    margin-bottom: 0.45rem;
}}
.ks-bar-fill {{
    height: 100%;
    background: {SIENNA};
    border-radius: 99px;
}}
.ks-lead-meta {{
    font-size: 0.78rem;
    color: #D9D1C5;
}}
.ks-winner-banner {{
    background: {SURFACE};
    border: 1px solid {RULE};
    border-left: 4px solid {SIENNA};
    border-radius: 6px;
    padding: 0.95rem 1.2rem;
    margin-bottom: 1rem;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
}}
.ks-winner-name {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.35rem;
    font-weight: 600;
    color: {INK};
    margin: 0.15rem 0 0 0;
}}
.ks-winner-stats {{
    display: flex;
    flex-wrap: wrap;
    gap: 1.5rem;
}}
.ks-stat-item {{
    display: flex;
    flex-direction: column;
}}
.ks-stat-k {{
    font-size: 0.66rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: {MUTED};
    font-weight: 600;
}}
.ks-stat-v {{
    font-size: 1.05rem;
    font-weight: 700;
    color: {INK};
}}
.ks-section-title {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: {INK};
    margin: 0.15rem 0 0.1rem 0;
}}
.ks-section-note {{
    font-size: 0.84rem;
    color: {MUTED};
    margin: 0 0 0.75rem 0;
}}
.ks-signal-badge {{
    display: inline-block;
    padding: 0.22rem 0.65rem;
    border-radius: 3px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}}
.ks-badge-buy {{ background: #E3F0E6; color: {FOREST}; }}
.ks-badge-hold {{ background: #F5ECD8; color: #8A5E14; }}
.ks-badge-sell {{ background: #F8E2E2; color: {CRIMSON}; }}
[data-testid="stMetric"] {{
    background: {SURFACE};
    border: 1px solid {RULE};
    border-radius: 8px;
    padding: 0.95rem 1.05rem;
    min-width: 0;
}}
[data-testid="stMetricLabel"] {{
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-size: 0.68rem;
    color: {MUTED};
}}
[data-testid="stMetricValue"] {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: clamp(1.3rem, 2.2vw, 1.9rem);
    color: {INK};
}}
[data-baseweb="tab-list"] {{
    gap: 1.4rem;
    border-bottom: 1px solid {RULE};
    margin-bottom: 1.15rem;
}}
button[data-baseweb="tab"] {{
    padding: 0.55rem 0.1rem;
    font-size: 0.88rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    color: {MUTED};
    background: transparent;
}}
button[data-baseweb="tab"][aria-selected="true"] {{
    color: {INK};
}}
[data-baseweb="tab-highlight"] {{
    background-color: {SIENNA} !important;
    height: 2px !important;
}}
[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {SURFACE};
    border-color: {RULE};
    border-radius: 8px;
}}
</style>
""",
    unsafe_allow_html=True,
)


def _fmt_num(val: object, fmt: str, scale: float = 1.0, suffix: str = "") -> str:
    """Safely format a numeric cell for metric display."""
    if pd.isna(val):
        return "—"
    return f"{float(val) * scale:{fmt}}{suffix}"


def _style_chart(chart: alt.Chart) -> alt.Chart:
    """Apply consistent warm-editorial styling to an Altair chart."""
    return (
        chart.properties(background="transparent")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor="#4D4841",
            titleColor="#4D4841",
            gridColor="#EAE3D8",
            domainColor=RULE,
            tickColor=RULE,
            labelFontSize=11,
            titleFontSize=11,
        )
        .configure_legend(
            labelColor="#3B3731",
            titleColor="#3B3731",
            labelFontSize=11,
            symbolStrokeWidth=2.5,
        )
    )


def cumulative_return_chart(curves: pd.DataFrame) -> alt.Chart:
    renamed = curves.rename(
        columns={
            "ML_Strategy": "ML Strategy",
            "Equal_Weight_Top50": "Equal-Weight Top 50",
            "Momentum_Baseline": "Momentum Baseline",
        }
    ).melt("Date", var_name="Strategy", value_name="Growth")
    renamed["Return"] = renamed["Growth"] - 1.0

    ml_area = (
        alt.Chart(renamed[renamed["Strategy"] == "ML Strategy"])
        .mark_area(color=SIENNA, opacity=0.10, line=False)
        .encode(x=alt.X("Date:T", title=None), y=alt.Y("Return:Q"))
    )
    lines = (
        alt.Chart(renamed)
        .mark_line(strokeWidth=2.4)
        .encode(
            x=alt.X("Date:T", title=None),
            y=alt.Y("Return:Q", title="Cumulative Return", axis=alt.Axis(format=".0%")),
            color=alt.Color(
                "Strategy:N",
                scale=alt.Scale(
                    domain=["ML Strategy", "Equal-Weight Top 50", "Momentum Baseline"],
                    range=[SIENNA, SLATE_TEAL, BRONZE],
                ),
                legend=alt.Legend(orient="top", title=None, direction="horizontal"),
            ),
            strokeDash=alt.StrokeDash(
                "Strategy:N",
                scale=alt.Scale(
                    domain=["ML Strategy", "Equal-Weight Top 50", "Momentum Baseline"],
                    range=[[1, 0], [5, 3], [2, 3]],
                ),
                legend=None,
            ),
            tooltip=[
                alt.Tooltip("Date:T", format="%b %d, %Y"),
                "Strategy:N",
                alt.Tooltip("Return:Q", format=".2%"),
            ],
        )
    )
    return _style_chart((ml_area + lines).properties(height=280).interactive(bind_y=False))


def drawdown_chart(curves: pd.DataFrame) -> alt.Chart:
    dd = pd.DataFrame({"Date": curves["Date"]})
    dd["ML Strategy"] = curves["ML_Strategy"] / curves["ML_Strategy"].cummax() - 1.0
    dd["Equal-Weight Top 50"] = (
        curves["Equal_Weight_Top50"] / curves["Equal_Weight_Top50"].cummax() - 1.0
    )
    melted = dd.melt("Date", var_name="Strategy", value_name="Drawdown")

    ml_fill = (
        alt.Chart(melted[melted["Strategy"] == "ML Strategy"])
        .mark_area(color=CRIMSON, opacity=0.22, line={"color": CRIMSON, "strokeWidth": 1.6})
        .encode(
            x=alt.X("Date:T", title=None),
            y=alt.Y("Drawdown:Q", title="Drawdown", axis=alt.Axis(format=".0%")),
            tooltip=[
                alt.Tooltip("Date:T", format="%b %d, %Y"),
                "Strategy:N",
                alt.Tooltip("Drawdown:Q", format=".2%"),
            ],
        )
    )
    eq_line = (
        alt.Chart(melted[melted["Strategy"] == "Equal-Weight Top 50"])
        .mark_line(color=SLATE_TEAL, strokeWidth=1.5, strokeDash=[4, 3])
        .encode(
            x=alt.X("Date:T", title=None),
            y=alt.Y("Drawdown:Q"),
            tooltip=[
                alt.Tooltip("Date:T", format="%b %d, %Y"),
                "Strategy:N",
                alt.Tooltip("Drawdown:Q", format=".2%"),
            ],
        )
    )
    return _style_chart((ml_fill + eq_line).properties(height=165))


def sector_donut_chart(sector_weights: dict[str, float]) -> alt.Chart:
    df = pd.DataFrame(sector_weights.items(), columns=["Sector", "Weight_Pct"])
    df["Share"] = df["Weight_Pct"] / 100.0
    palette = [SIENNA, SLATE_TEAL, FOREST, BRONZE, "#6D5A7A", "#C48A3A", "#4A7C7E", "#8A4F4F"]
    chart = (
        alt.Chart(df)
        .mark_arc(innerRadius=62, outerRadius=112, stroke=SURFACE, strokeWidth=2)
        .encode(
            theta=alt.Theta("Share:Q", stack=True),
            color=alt.Color(
                "Sector:N",
                scale=alt.Scale(range=palette),
                legend=alt.Legend(orient="bottom", columns=2, title=None, labelLimit=140),
            ),
            tooltip=["Sector:N", alt.Tooltip("Share:Q", title="Weight", format=".2%")],
        )
        .properties(height=300)
    )
    return _style_chart(chart)


def top_holdings_chart(holdings_df: pd.DataFrame) -> alt.Chart:
    top_df = holdings_df.head(12).copy()
    chart = (
        alt.Chart(top_df)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            x=alt.X("Weight:Q", title="Portfolio Weight", axis=alt.Axis(format=".1%")),
            y=alt.Y("Ticker:N", title=None, sort="-x"),
            color=alt.Color(
                "ML_Confidence:Q",
                title="ML Prob",
                scale=alt.Scale(range=["#D9A389", SIENNA]),
                legend=alt.Legend(orient="top", direction="horizontal", format=".0%"),
            ),
            tooltip=[
                "Ticker:N",
                "Sector:N",
                alt.Tooltip("Weight:Q", format=".2%"),
                alt.Tooltip("Allocation_USD:Q", title="Allocation", format="$,.0f"),
                alt.Tooltip("ML_Confidence:Q", title="ML Confidence", format=".2%"),
            ],
        )
        .properties(height=300)
    )
    return _style_chart(chart)


def signal_histogram_chart(signals_df: pd.DataFrame, threshold: float) -> alt.Chart:
    bars = (
        alt.Chart(signals_df)
        .mark_bar(color=SLATE_TEAL, cornerRadiusTopLeft=2, cornerRadiusTopRight=2, opacity=0.88)
        .encode(
            x=alt.X(
                "pred_prob:Q",
                bin=alt.Bin(maxbins=16),
                title="Predicted Upward Probability",
                axis=alt.Axis(format=".0%"),
            ),
            y=alt.Y("count():Q", title="Equities"),
            tooltip=[
                alt.Tooltip("pred_prob:Q", bin=alt.Bin(maxbins=16), title="Prob. Bin"),
                alt.Tooltip("count():Q", title="Count"),
            ],
        )
    )
    rule = (
        alt.Chart(pd.DataFrame({"threshold": [threshold]}))
        .mark_rule(color=SIENNA, strokeWidth=2, strokeDash=[5, 3])
        .encode(
            x="threshold:Q",
            tooltip=[alt.Tooltip("threshold:Q", title="Buy Threshold", format=".0%")],
        )
    )
    return _style_chart((bars + rule).properties(height=250))


def signal_mix_chart(signals_df: pd.DataFrame) -> alt.Chart:
    counts = (
        signals_df["pred_signal"]
        .value_counts()
        .reindex(["BUY", "HOLD", "SELL"], fill_value=0)
        .reset_index()
    )
    counts.columns = ["Signal", "Count"]
    chart = (
        alt.Chart(counts)
        .mark_arc(innerRadius=54, outerRadius=96, stroke=SURFACE, strokeWidth=2)
        .encode(
            theta=alt.Theta("Count:Q"),
            color=alt.Color(
                "Signal:N",
                scale=alt.Scale(domain=["BUY", "HOLD", "SELL"], range=[FOREST, AMBER, CRIMSON]),
                legend=alt.Legend(orient="bottom", direction="horizontal", title=None),
            ),
            tooltip=["Signal:N", "Count:Q"],
        )
        .properties(height=250)
    )
    return _style_chart(chart)


def grouped_model_chart(metrics_df: pd.DataFrame) -> alt.Chart:
    melted = metrics_df.melt(
        id_vars="Model",
        value_vars=["Accuracy", "ROC_AUC", "F1_Score"],
        var_name="Metric",
        value_name="Score",
    )
    melted["Metric"] = melted["Metric"].replace(
        {"ROC_AUC": "ROC AUC", "F1_Score": "F1 Score"}
    )
    chart = (
        alt.Chart(melted)
        .mark_bar(cornerRadiusTopLeft=2, cornerRadiusTopRight=2)
        .encode(
            x=alt.X("Metric:N", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 1]), title="Score"),
            xOffset="Model:N",
            color=alt.Color(
                "Model:N",
                scale=alt.Scale(range=[SIENNA, SLATE_TEAL, BRONZE, FOREST]),
                legend=alt.Legend(orient="bottom", direction="horizontal", title=None),
            ),
            tooltip=["Model:N", "Metric:N", alt.Tooltip("Score:Q", format=".4f")],
        )
        .properties(height=250)
    )
    return _style_chart(chart)


def single_metric_bar_chart(metrics_df: pd.DataFrame, metric_col: str, best_model: str) -> alt.Chart:
    label = metric_col.replace("_", " ")
    domain = None if metric_col == "Signal_Sharpe" else [0, 1]
    x_scale = alt.Scale(domain=domain) if domain else alt.Scale()
    chart = (
        alt.Chart(metrics_df)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            x=alt.X(f"{metric_col}:Q", title=label, scale=x_scale),
            y=alt.Y("Model:N", title=None, sort="-x"),
            color=alt.condition(
                alt.datum.Model == best_model,
                alt.value(SIENNA),
                alt.value("#B8B0A3"),
            ),
            tooltip=["Model:N", alt.Tooltip(f"{metric_col}:Q", title=label, format=".4f")],
        )
        .properties(height=250)
    )
    return _style_chart(chart)


# --- Sidebar Controls ---
with st.sidebar:
    st.header("Research Controls")
    capital = st.number_input(
        "Capital (USD)",
        min_value=1_000.0,
        value=100_000.0,
        step=5_000.0,
    )
    risk_choice = st.segmented_control(
        "Risk profile",
        options=["conservative", "moderate", "aggressive"],
        default="moderate",
        format_func=lambda r: r.title(),
        width="stretch",
    )
    risk_profile = risk_choice or "moderate"

    horizon_choice = st.segmented_control(
        "Prediction horizon",
        options=[5, 10, 20],
        default=20,
        format_func=lambda d: f"{d}d",
        width="stretch",
    )
    rebalance_horizon = int(horizon_choice or 20)

    with st.expander("Allocation parameters"):
        max_weight = st.slider("Single-position cap (%)", 4, 30, 12) / 100
        signal_threshold = st.slider("Min buy probability (%)", 45, 65, 52) / 100

    with st.expander("Data & integrations"):
        cloud_enabled = st.toggle("Enable optional integrations")
        cloud_config = CloudConfig()
        if cloud_enabled:
            cloud_config.alpha_vantage_api_key = (
                st.text_input(
                    "Alpha Vantage API key",
                    type="password",
                    value=cloud_config.alpha_vantage_api_key or "",
                )
                or None
            )
            cloud_config.aws_access_key_id = (
                st.text_input(
                    "AWS access key ID",
                    type="password",
                    value=cloud_config.aws_access_key_id or "",
                )
                or None
            )
            cloud_config.aws_secret_access_key = (
                st.text_input(
                    "AWS secret access key",
                    type="password",
                    value=cloud_config.aws_secret_access_key or "",
                )
                or None
            )
            cloud_config.aws_lex_bot_id = (
                st.text_input("Lex bot ID", value=cloud_config.aws_lex_bot_id or "") or None
            )
            cloud_config.aws_lex_bot_alias_id = (
                st.text_input(
                    "Lex alias ID", value=cloud_config.aws_lex_bot_alias_id or ""
                )
                or None
            )
            cloud_config.dialogflow_project_id = (
                st.text_input(
                    "Dialogflow project ID",
                    value=cloud_config.dialogflow_project_id or "",
                )
                or None
            )
            st.caption("Dialogflow uses the service account set in your environment.")
        else:
            cloud_config = replace(
                cloud_config,
                alpha_vantage_api_key=None,
                aws_access_key_id=None,
                aws_secret_access_key=None,
                dialogflow_project_id=None,
                openai_api_key=None,
                gemini_api_key=None,
            )
        refresh = st.button("Refresh data & retrain", width="stretch")

    st.divider()
    st.caption("AI Robo-Advisor · Research and simulated paper trading only.")


def get_bot() -> RoboAdvisorBot:
    """Keep the fitted models and paper-trade ledger in the current session."""
    previous_bot = st.session_state.get("bot")
    training_settings = (rebalance_horizon, cloud_config.alpha_vantage_api_key)
    if (
        previous_bot is None
        or refresh
        or st.session_state.get("training_settings") != training_settings
    ):
        with st.spinner("Fitting models and running walk-forward backtest…"):
            bot = RoboAdvisorBot(cloud_config)
            bot.initialize(horizon_days=rebalance_horizon, force_refresh=refresh)
        if previous_bot is not None:
            bot.trade_ledger = previous_bot.trade_ledger
        st.session_state.bot = bot
        st.session_state.training_settings = training_settings

    bot = st.session_state.bot
    bot.cloud_config = cloud_config
    return bot


bot = get_bot()
allocation = bot.recommend_portfolio(
    capital=capital,
    risk_profile=risk_profile,
    max_weight=max_weight,
    signal_threshold=signal_threshold,
    save_plots=False,
)
signals_df = bot.get_latest_signals()
model_result = bot.model_result
backtest_summary = bot.backtest_result.summary_df
tickers_count = int(bot.ohlcv_df["Ticker"].nunique())

# --- Editorial Masthead ---
st.markdown(
    f"""
<div class="ks-masthead">
    <div>
        <div class="ks-brand-row">
            <span class="ks-mark">▲</span>
            <span class="ks-wordmark">Research Dashboard</span>
        </div>
        <h1 class="ks-title">AI Robo-Advisor &amp; ML Algorithmic Trading System</h1>
        <p class="ks-subtitle">Portfolio optimization, cross-sectional signal diagnostics, and walk-forward backtesting across 50 large-cap U.S. stocks.</p>
    </div>
    <div class="ks-status-strip">
        <div class="ks-chip">
            <span class="ks-chip-label">Data source</span>
            <span class="ks-chip-value">{html.escape(str(bot.data_source))}</span>
        </div>
        <div class="ks-chip">
            <span class="ks-chip-label">Active model</span>
            <span class="ks-chip-value">{html.escape(str(model_result.best_model_name))}</span>
        </div>
        <div class="ks-chip">
            <span class="ks-chip-label">Horizon</span>
            <span class="ks-chip-value">{rebalance_horizon} trading days</span>
        </div>
        <div class="ks-chip">
            <span class="ks-chip-label">Universe</span>
            <span class="ks-chip-value">{tickers_count} equities</span>
        </div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# --- Workspace Tabs ---
tab_alloc, tab_signals, tab_models, tab_backtest, tab_advisor, tab_serverless = st.tabs(
    ["Allocation", "Signal Desk", "Model Lab", "Backtest", "Advisor", "Serverless"]
)

# =============================================================================
# 1. Allocation
# =============================================================================
with tab_alloc:
    invested_pct = (
        min(max(allocation.invested_capital / allocation.total_capital, 0.0), 1.0) * 100
        if allocation.total_capital > 0
        else 0.0
    )
    c_lead, c_m1, c_m2, c_m3 = st.columns([1.45, 1, 1, 1], gap="medium")
    with c_lead:
        st.markdown(
            f"""
<div class="ks-lead-card">
    <div class="ks-lead-label">Deployed Capital · {html.escape(risk_profile.title())}</div>
    <div class="ks-lead-value">${allocation.invested_capital:,.0f}</div>
    <div class="ks-bar-track"><div class="ks-bar-fill" style="width: {invested_pct:.1f}%"></div></div>
    <div class="ks-lead-meta">{invested_pct:.1f}% of ${allocation.total_capital:,.0f} allocated across {len(allocation.holdings_df)} positions · Sharpe {allocation.expected_sharpe_ratio:.2f}</div>
</div>
""",
            unsafe_allow_html=True,
        )
    c_m1.metric("Expected Annual Return", f"{allocation.expected_annual_return:.2%}")
    c_m2.metric("Annual Volatility", f"{allocation.expected_annual_volatility:.2%}")
    c_m3.metric("Cash Reserve", f"${allocation.cash_reserve:,.0f}")

    st.write("")
    col_donut, col_bars = st.columns([2, 3], gap="large")
    with col_donut:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Sector Allocation</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="ks-section-note">Distribution across {len(allocation.sector_weights)} sectors</div>',
                unsafe_allow_html=True,
            )
            if allocation.sector_weights:
                st.altair_chart(sector_donut_chart(allocation.sector_weights), width="stretch")
            else:
                st.info("No active positions under the current constraints.")

    with col_bars:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Leading Positions</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="ks-section-note">Top 12 holdings shaded by ML upward probability</div>',
                unsafe_allow_html=True,
            )
            if not allocation.holdings_df.empty:
                st.altair_chart(top_holdings_chart(allocation.holdings_df), width="stretch")
            else:
                st.info("Adjust the signal threshold to populate holdings.")

    st.write("")
    with st.container(border=True):
        hdr_l, hdr_r = st.columns([3, 2])
        with hdr_l:
            st.markdown('<div class="ks-section-title">Target Holdings Schedule</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="ks-section-note">Mean-variance weights tilted by out-of-sample ML conviction</div>',
                unsafe_allow_html=True,
            )
        all_sectors = sorted(allocation.holdings_df["Sector"].unique().tolist()) if not allocation.holdings_df.empty else []
        with hdr_r:
            selected_sectors = st.multiselect(
                "Filter sectors",
                options=all_sectors,
                placeholder="All sectors",
                label_visibility="collapsed",
            )

        holdings_view = allocation.holdings_df.drop(columns=["Weight_Pct"], errors="ignore")
        if selected_sectors:
            holdings_view = holdings_view[holdings_view["Sector"].isin(selected_sectors)]

        st.dataframe(
            holdings_view,
            hide_index=True,
            width="stretch",
            column_config={
                "Weight": st.column_config.NumberColumn("Weight", format="percent"),
                "Allocation_USD": st.column_config.NumberColumn("Allocation", format="dollar"),
                "Latest_Price": st.column_config.NumberColumn("Price", format="dollar"),
                "ML_Confidence": st.column_config.NumberColumn("ML Confidence", format="percent"),
            },
        )

        act_dl, act_exec, _ = st.columns([1.2, 1.2, 2.6])
        act_dl.download_button(
            "Export holdings CSV",
            allocation.holdings_df.to_csv(index=False).encode("utf-8"),
            file_name="portfolio-holdings.csv",
            mime="text/csv",
            width="stretch",
        )
        if act_exec.button(
            "Execute paper trades",
            type="primary",
            disabled=allocation.holdings_df.empty,
            width="stretch",
        ):
            orders = bot.execute_paper_trades(allocation)
            st.success(f"Recorded {len(orders)} simulated paper-trading orders.")

    if bot.trade_ledger:
        total_notional = sum(o.get("notional_usd", 0.0) for o in bot.trade_ledger)
        with st.expander(
            f"Paper-trade ledger · {len(bot.trade_ledger)} orders (${total_notional:,.0f} notional)"
        ):
            st.dataframe(bot.trade_ledger, hide_index=True, width="stretch")

# =============================================================================
# 2. Signal Desk
# =============================================================================
with tab_signals:
    buy_n = int((signals_df["pred_signal"] == "BUY").sum())
    hold_n = int((signals_df["pred_signal"] == "HOLD").sum())
    sell_n = int((signals_df["pred_signal"] == "SELL").sum())
    mean_prob = float(signals_df["pred_prob"].mean()) if not signals_df.empty else 0.0

    s1, s2, s3, s4 = st.columns(4)
    s1.metric("BUY Signals", f"{buy_n}")
    s2.metric("HOLD Signals", f"{hold_n}")
    s3.metric("SELL Signals", f"{sell_n}")
    s4.metric("Mean Upward Prob.", f"{mean_prob:.1%}")

    st.write("")
    sc_l, sc_r = st.columns([3, 2], gap="large")
    with sc_l:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Probability Distribution</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="ks-section-note">Latest cross-sectional scores vs {signal_threshold:.0%} buy threshold (dashed rule)</div>',
                unsafe_allow_html=True,
            )
            st.altair_chart(signal_histogram_chart(signals_df, signal_threshold), width="stretch")
    with sc_r:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Signal Mix</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="ks-section-note">BUY (≥55%), HOLD (45–55%), SELL (≤45%)</div>',
                unsafe_allow_html=True,
            )
            st.altair_chart(signal_mix_chart(signals_df), width="stretch")

    st.write("")
    sig_bull, sig_bear = st.columns(2, gap="large")
    display_cols = ["Ticker", "Close", "pred_prob", "pred_signal"]
    sig_col_cfg = {
        "Close": st.column_config.NumberColumn("Close", format="dollar"),
        "pred_prob": st.column_config.NumberColumn("ML Prob.", format="percent"),
        "pred_signal": st.column_config.TextColumn("Signal"),
    }
    with sig_bull:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Top 10 Bullish Signals</div>', unsafe_allow_html=True)
            st.dataframe(
                signals_df.head(10)[display_cols],
                hide_index=True,
                width="stretch",
                column_config=sig_col_cfg,
            )
    with sig_bear:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Bottom 10 Cautious Signals</div>', unsafe_allow_html=True)
            st.dataframe(
                signals_df.tail(10).sort_values("pred_prob", ascending=True)[display_cols],
                hide_index=True,
                width="stretch",
                column_config=sig_col_cfg,
            )

    st.write("")
    with st.container(border=True):
        st.markdown('<div class="ks-section-title">Equity Spotlight</div>', unsafe_allow_html=True)
        spot_l, spot_r = st.columns([1.2, 3])
        with spot_l:
            chosen = st.selectbox(
                "Inspect ticker",
                options=signals_df["Ticker"].tolist(),
                index=0,
            )
            sig_row = signals_df[signals_df["Ticker"] == chosen].iloc[0]
            sig_val = str(sig_row["pred_signal"])
            badge_cls = (
                "ks-badge-buy"
                if sig_val == "BUY"
                else ("ks-badge-sell" if sig_val == "SELL" else "ks-badge-hold")
            )
            st.markdown(
                f"""
<div style="margin-top:0.5rem;">
    <span class="ks-signal-badge {badge_cls}">{html.escape(sig_val)}</span>
    <div style="font-size:1.5rem;font-family:Georgia,serif;margin-top:0.4rem;color:{INK};">${float(sig_row['Close']):,.2f}</div>
    <div style="font-size:0.84rem;color:{MUTED};">Upward probability: <strong>{float(sig_row['pred_prob']):.2%}</strong></div>
</div>
""",
                unsafe_allow_html=True,
            )
        with spot_r:
            fdf = bot.fundamentals_df
            fmatch = fdf[fdf["Ticker"] == chosen]
            if not fmatch.empty:
                fr = fmatch.iloc[0]
                f1, f2, f3, f4 = st.columns(4)
                f1.metric("P/E Ratio", _fmt_num(fr["PE_Ratio"], ".2f"))
                f2.metric("P/B Ratio", _fmt_num(fr["PB_Ratio"], ".2f"))
                f3.metric("ROE", _fmt_num(fr["ROE"], ".1f", scale=100, suffix="%"))
                f4.metric("Profit Margin", _fmt_num(fr["Profit_Margin"], ".1f", scale=100, suffix="%"))
                f5, f6, f7, f8 = st.columns(4)
                f5.metric("Revenue Growth", _fmt_num(fr["Revenue_Growth"], ".1f", scale=100, suffix="%"))
                f6.metric("Debt / Equity", _fmt_num(fr["Debt_to_Equity"], ".1f"))
                f7.metric("Beta", _fmt_num(fr["Beta"], ".2f"))
                f8.metric("Dividend Yield", _fmt_num(fr["Dividend_Yield"], ".2f", suffix="%"))
            else:
                st.caption(f"No fundamental snapshot available for {chosen}.")

# =============================================================================
# 3. Model Lab
# =============================================================================
with tab_models:
    best_row = model_result.metrics_df[
        model_result.metrics_df["Model"] == model_result.best_model_name
    ].iloc[0]
    st.markdown(
        f"""
<div class="ks-winner-banner">
    <div>
        <div class="ks-chip-label">Selected Classifier</div>
        <div class="ks-winner-name">{html.escape(str(model_result.best_model_name))}</div>
    </div>
    <div class="ks-winner-stats">
        <div class="ks-stat-item"><span class="ks-stat-k">ROC AUC</span><span class="ks-stat-v">{float(best_row['ROC_AUC']):.4f}</span></div>
        <div class="ks-stat-item"><span class="ks-stat-k">Accuracy</span><span class="ks-stat-v">{float(best_row['Accuracy']):.4f}</span></div>
        <div class="ks-stat-item"><span class="ks-stat-k">F1 Score</span><span class="ks-stat-v">{float(best_row['F1_Score']):.4f}</span></div>
        <div class="ks-stat-item"><span class="ks-stat-k">Signal Sharpe</span><span class="ks-stat-v">{float(best_row['Signal_Sharpe']):.3f}</span></div>
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    m_left, m_right = st.columns(2, gap="large")
    with m_left:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Rank by Metric</div>', unsafe_allow_html=True)
            chosen_metric = st.segmented_control(
                "Metric",
                options=["ROC_AUC", "Accuracy", "F1_Score", "Precision", "Recall", "Signal_Sharpe"],
                default="ROC_AUC",
                format_func=lambda m: m.replace("_", " "),
                label_visibility="collapsed",
            )
            metric_key = chosen_metric or "ROC_AUC"
            st.altair_chart(
                single_metric_bar_chart(
                    model_result.metrics_df, metric_key, model_result.best_model_name
                ),
                width="stretch",
            )
    with m_right:
        with st.container(border=True):
            st.markdown('<div class="ks-section-title">Side-by-Side Comparison</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="ks-section-note">Accuracy, ROC AUC, and F1 on the time-ordered holdout set</div>',
                unsafe_allow_html=True,
            )
            st.altair_chart(grouped_model_chart(model_result.metrics_df), width="stretch")

    st.write("")
    with st.container(border=True):
        st.markdown('<div class="ks-section-title">Evaluation Table</div>', unsafe_allow_html=True)
        st.dataframe(
            model_result.metrics_df.rename(
                columns=lambda c: c.replace("_", " ")
            ),
            hide_index=True,
            width="stretch",
        )
        if model_result.tuned_params:
            with st.expander(f"Tuned hyperparameters · {model_result.best_model_name}"):
                st.json(model_result.tuned_params)

# =============================================================================
# 4. Backtest
# =============================================================================
with tab_backtest:
    ml_row = backtest_summary[backtest_summary["Strategy"] == "ML-Optimized Strategy"].iloc[0]
    eq_row = backtest_summary[backtest_summary["Strategy"] == "Actual Equal-Weight Top 50"].iloc[0]
    alpha_pct = float(ml_row["Cumulative_Return_Pct"]) - float(eq_row["Cumulative_Return_Pct"])

    b1, b2, b3, b4 = st.columns(4)
    b1.metric(
        "ML Cumulative Return",
        f"{float(ml_row['Cumulative_Return_Pct']):.2f}%",
        delta=f"{alpha_pct:+.2f} pp vs Eq-Wt",
    )
    b2.metric("ML Sharpe Ratio", f"{float(ml_row['Sharpe_Ratio']):.2f}")
    b3.metric("Max Drawdown", f"{float(ml_row['Max_Drawdown_Pct']):.2f}%")
    b4.metric("Daily Win Rate", f"{float(ml_row['Daily_Win_Rate_Pct']):.1f}%")

    st.write("")
    with st.container(border=True):
        st.markdown('<div class="ks-section-title">Equity Curve & Drawdown Profile</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="ks-section-note">Walk-forward ML strategy versus equal-weight top-50 and 20-day momentum benchmarks</div>',
            unsafe_allow_html=True,
        )
        st.altair_chart(cumulative_return_chart(bot.backtest_result.curves_df), width="stretch")
        st.altair_chart(drawdown_chart(bot.backtest_result.curves_df), width="stretch")

    st.write("")
    with st.container(border=True):
        st.markdown('<div class="ks-section-title">Strategy Summary</div>', unsafe_allow_html=True)
        st.dataframe(
            backtest_summary.rename(
                columns=lambda c: c.replace("_Pct", " (%)").replace("_", " ")
            ),
            hide_index=True,
            width="stretch",
        )

# =============================================================================
# 5. Advisor
# =============================================================================
with tab_advisor:
    st.markdown('<div class="ks-section-title">Research Advisor</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="ks-section-note">Backend: {html.escape(cloud_config.mode_summary()["chatbot"])}</div>',
        unsafe_allow_html=True,
    )

    starter_prompts = [
        ("Top ML signals", "Show me the top ML trading signals"),
        ("Compare models", "Compare the ML models"),
        ("Backtest summary", "Show backtest performance and Sharpe ratio"),
        ("AAPL fundamentals", "Show fundamentals for AAPL"),
    ]
    p_cols = st.columns(len(starter_prompts))
    queued_prompt = None
    for col, (btn_label, full_q) in zip(p_cols, starter_prompts):
        if col.button(btn_label, width="stretch", key=f"starter_{btn_label}"):
            queued_prompt = full_q

    history = st.session_state.setdefault(
        "chat_history",
        [
            {
                "role": "assistant",
                "content": (
                    "Ask about portfolio allocation, cross-sectional ML signals, "
                    "classifier scores, backtest metrics, or company fundamentals."
                ),
            }
        ],
    )
    with st.container(height=360, border=True):
        for message in history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    typed_prompt = st.chat_input("Ask the advisor (e.g., Optimize a conservative portfolio for $75,000)")
    active_prompt = typed_prompt or queued_prompt
    if active_prompt:
        with st.spinner("Drafting response…"):
            response = FinancialAdvisorChatbot(bot, cloud_config).reply(active_prompt)
        history.extend(
            [
                {"role": "user", "content": active_prompt},
                {
                    "role": "assistant",
                    "content": f"{response.message}\n\n*{response.backend} · {response.intent}*",
                },
            ]
        )
        st.rerun()

# =============================================================================
# 6. Serverless
# =============================================================================
with tab_serverless:
    st.markdown('<div class="ks-section-title">Serverless Event Sandbox</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ks-section-note">Invoke the local AWS Lambda handler directly with structured JSON events.</div>',
        unsafe_allow_html=True,
    )

    presets = {
        "Optimize": {"action": "optimize", "capital": capital, "risk_profile": risk_profile},
        "Chat (Signal)": {"action": "chat", "message": "Show signal for NVDA"},
        "Backtest Summary": {"action": "summary"},
        "Execute Paper": {"action": "execute"},
    }
    pr_cols = st.columns(len(presets))
    if "lambda_payload_text" not in st.session_state:
        st.session_state.lambda_payload_text = json.dumps(presets["Optimize"], indent=2)
    for col, (label, body) in zip(pr_cols, presets.items()):
        if col.button(label, width="stretch", key=f"preset_{label}"):
            st.session_state.lambda_payload_text = json.dumps(body, indent=2)

    srv_in, srv_out = st.columns(2, gap="large")
    with srv_in:
        with st.container(border=True):
            payload = st.text_area(
                "Event JSON payload",
                key="lambda_payload_text",
                height=195,
            )
            run_clicked = st.button("Invoke handler", type="primary", width="stretch")

    with srv_out:
        with st.container(border=True):
            st.markdown("**Handler response**")
            if run_clicked:
                try:
                    event = json.loads(payload)
                    if not isinstance(event, dict):
                        raise ValueError("Payload must be a JSON object.")
                    result = lambda_handler(event)
                    st.session_state.lambda_last_result = result
                    st.session_state.lambda_last_error = None
                except (ValueError, TypeError, KeyError, AttributeError) as error:
                    st.session_state.lambda_last_result = None
                    st.session_state.lambda_last_error = str(error)

            last_err = st.session_state.get("lambda_last_error")
            last_res = st.session_state.get("lambda_last_result")
            if last_err:
                st.error(f"Invalid event: {last_err}")
            elif last_res is not None:
                status_code = last_res.get("statusCode", 200)
                st.caption(f"Status code: **{status_code}**")
                st.json(json.loads(last_res["body"]) if "body" in last_res else last_res)
            else:
                st.caption("Select a preset or edit the JSON payload, then click **Invoke handler**.")
