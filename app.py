import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

# Configure an ultra-wide, immersive dark-themed dashboard container
st.set_page_config(page_title="AlphaQuant Elite Terminal", layout="wide", initial_sidebar_state="expanded")

st.title("🦅 AlphaQuant Intelligence Terminal")
st.caption("Institutional Grade Quantitative Analytics • Corporate Fundamental Matrix Engine")

# Sidebar Parameter Panel
st.sidebar.markdown("## 🎛️ Market Registry Control")
ticker_input = st.sidebar.text_input("Enter Global Asset Symbol:", value="RELIANCE.NS")
ticker_symbol = ticker_input.strip().upper()

st.sidebar.markdown("""
---
### 💡 Registry Guide
* **Indian NSE Registry:** Append `.NS` (e.g., `TCS.NS`, `TATAMOTORS.NS`, `INFY.NS`)
* **Global US Registry:** Use direct symbols (e.g., `AAPL`, `NVDA`, `TSLA`)
""")

if ticker_symbol:
    try:
        # Fetch institutional-grade data feeds
        stock = yf.Ticker(ticker_symbol)
        df_math = stock.history(period="1y")
        info = stock.info
        
        # Safe asset verification fallback execution
        if df_math.empty or not info or len(info) <= 3:
            st.error(f"❌ Asset Symbol '{ticker_input.upper()}' could not be matched inside global exchange registries.")
            st.stop()

        # Dynamic currency localized styling
        currency_symbol = "₹" if ".NS" in ticker_symbol or ".BO" in ticker_symbol else "$"
        
        # ----------------------------------------------------
        # TOP ROW: CORPORATE IDENTIFICATION & MARGINS
        # ----------------------------------------------------
        company_name = info.get('longName', ticker_symbol)
        st.header(f"📊 {company_name} Metrics Matrix")
        
        # Core Price Calculations
        current_price = info.get('currentPrice') if info.get('currentPrice') is not None else df_math['Close'].iloc[-1]
        prev_close = info.get('previousClose') if info.get('previousClose') is not None else current_price
        price_change = current_price - prev_close
        pct_change = (price_change / prev_close) * 100 if prev_close else 0
        
        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        with m_col1:
            st.metric("Live Execution Price", f"{currency_symbol}{current_price:,.2f}", f"{price_change:+,.2f} ({pct_change:+.2f}%)")
        with m_col2:
            st.metric("Market Capitalization", f"{currency_symbol}{info.get('marketCap', 0):,}" if info.get('marketCap') else "N/A")
        with m_col3:
            # Safely fetch institutional target price consensus
            target_mean = info.get('targetMeanPrice', 'N/A')
            target_display = f"{currency_symbol}{target_mean:,.2f}" if isinstance(target_mean, (int, float)) else "N/A"
            st.metric("Consensus Target Estimate", target_display)
        with m_col4:
            # Dividend profiling metrics vector
            div_rate = info.get('dividendYield', 0)
            div_display = f"{div_rate * 100:.2f}%" if div_rate else "0.00%"
            st.metric("Trailing Dividend Yield", div_display)

        st.markdown("---")

        # ----------------------------------------------------
        # SECTION 1: CORPORATE STRATEGY & BUSINESS OVERVIEW
        # ----------------------------------------------------
        st.subheader("🏢 Corporate Operational Blueprint & Macro Profile")
        with st.expander("👁️ Click to expand full business overview & structural roadmap", expanded=True):
            biz_col1, biz_col2 = st.columns([2, 1])
            with biz_col1:
                st.markdown("#### Business Profile Summary")
                st.write(info.get('longBusinessSummary', 'Corporate operational blueprint description not currently filed in public registry.'))
            with biz_col2:
                st.markdown("#### Sector Footprint")
                st.markdown(f"**Sector:** `{info.get('sector', 'N/A')}`")
                st.markdown(f"**Industry:** `{info.get('industry', 'N/A')}`")
                st.markdown(f"**Fulltime Staffing:** `{info.get('fullTimeEmployees', 'N/A'):,}`" if info.get('fullTimeEmployees') else "**Fulltime Staffing:** N/A")
                st.markdown(f"**Primary Registry Exchange:** `{info.get('exchange', 'N/A')}`")

        st.markdown("---")

        # ----------------------------------------------------
        # SECTION 2: MULTI-HORIZON QUANT ALIGNMENT STRATEGIES
        # ----------------------------------------------------
        st.subheader("🎯 Multi-Horizon Investment Horizon Signals")
        
        if len(df_math) >= 20:
            close_prices = df_math['Close']
            
            # Form technical math baselines
            sma_20 = close_prices.rolling(window=20).mean().iloc[-1]
            sma_50 = close_prices.rolling(window=50).mean().iloc[-1]
            
            delta = close_prices.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean().iloc[-1]
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean().iloc[-1]
            rs = gain / loss if loss != 0 else 0
            rsi_14 = 100 - (100 / (1 + rs)) if loss != 0 else 100
            
            latest = current_price
            d_ago = close_prices.iloc[-2] if len(close_prices) >= 2 else latest
            w_ago = close_prices.iloc[-5] if len(close_prices) >= 5 else latest
            m_ago = close_prices.iloc[-21] if len(close_prices) >= 21 else latest
            y_ago = close_prices.iloc[0]

            # Structural configuration definitions for different investing durations
            horizons = {
                "⚡ Short-Term Play (1D to 1W)": {
                    "return": (latest - w_ago) / w_ago if w_ago else 0,
                    "ma": sma_20,
                    "desc": "Tracks fast momentum, velocity shifts, and short-term swing setups."
                },
                "📈 Long-Term Play (Months to Years)": {
                    "return": (latest - y_ago) / y_ago if y_ago else 0,
                    "ma": sma_50,
                    "desc": "Monitors institutional accumulation patterns and structural trend-following support."
                }
            }

            h_cols = st.columns(2)
            for idx, (title, meta) in enumerate(horizons.items()):
                with h_cols[idx]:
                    ret_val = meta["return"]
                    moving_avg = meta["ma"]
                    
                    # Commercially clear strategy engine assignment logic
                    if current_price > moving_avg and rsi_14 < 68:
                        strategy_label = "✅ BULLISH MOMENTUM ACCUMULATION"
                        action_insight = "Asset shows strong momentum with healthy room for upside."
                    elif current_price > moving_avg and rsi_14 >= 68:
                        strategy_label = "⚠️ EXTENDED CONSOLIDATION EXPECTED"
                        action_insight = "Asset remains structurally strong, but short-term metrics indicate overextended buying levels."
                    elif current_price < moving_avg and rsi_14 > 32:
                        strategy_label = "📉 BEARISH PATIENCE REQUIRED"
                        action_insight = "Trading below moving averages. Wait for price stabilization."
                    elif rsi_14 <= 32:
                        strategy_label = "🔥 UNDERVALUED VALUE ZONE"
                        action_insight = "Strong technical seller exhaustion reached. Potential accumulation opportunity."
                    else:
                        strategy_label = "🔄 NEUTRAL CHOPPY ZONE"
                        action_insight = "Consolidating without clear directional bias."

                    # Using Streamlit's native premium container box to completely replace old custom CSS rules
                    with st.container(border=True):
                        st.markdown(f"### {title}")
                        st.metric("Calculated Return Profile", f"{ret_val*100:+.2f}%")
                        st.markdown(f"**Quant Alignment State:** `{strategy_label}`")
                        st.caption(f"**Horizon Analytics:** {meta['desc']}")
                        st.info(f"💡 **Actionable Analysis:** {action_insight}")
                    
            st.write(f"📊 *Engine Technical Readout Matrix: 14-Day RSI is hovering at **{rsi_14:.2f}** | 20-Day SMA support sits at **{currency_symbol}{sma_20:,.2f}**.*")
        else:
            st.warning("Insufficient trading frequency historical data to form indicators.")

        st.markdown("---")

        # ----------------------------------------------------
        # SECTION 3: FUNDAMENTALS & COMPOUNDING TRAJECTORY
        # ----------------------------------------------------
        st.subheader("📊 Fundamental Scoring Vectors & Growth Stability")
        
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            st.markdown("#### Valuation Multiples & Business Health")
            
            fundamental_rows = {
                "Trailing P/E Ratio": info.get('trailingPE', 'N/A'),
                "Forward P/E Target (1Yr)": info.get('forwardPE', 'N/A'),
                "Price-to-Earnings-Growth (PEG)": info.get('pegRatio', 'N/A'),
                "Net Corporate Profit Margins": f"{info.get('profitMargins', 0)*100:.2f}%" if info.get('profitMargins') else "N/A",
                "Return on Equity (ROE Core)": f"{info.get('returnOnEquity', 0)*100:.2f}%" if info.get('returnOnEquity') else "N/A",
                "Year-over-Year Revenue Growth Velocity": f"{info.get('revenueGrowth', 0)*100:.2f}%" if info.get('revenueGrowth') else "N/A",
                "Dividend Payout Ratio": f"{info.get('payoutRatio', 0)*100:.2f}%" if info.get('payoutRatio') else "N/A"
            }
            
            f_df = pd.DataFrame({
                "Fundamental Analytics Vector": list(fundamental_rows.keys()),
                "Current Corporate Status": list(fundamental_rows.values())
            })
            st.table(f_df)
            
        with f_col2:
            st.markdown("#### Long-Term Generational ROI Compounding")
            hist_max = stock.history(period="max")
            
            if not hist_max.empty:
                def evaluate_cagr(days):
                    if len(hist_max) > days:
                        base_val = hist_max['Close'].iloc[-days]
                        if base_val <= 0: return "Data Void"
                        total_growth = (current_price - base_val) / base_val
                        cagr = ((current_price / base_val) ** (1 / (days / 252))) - 1
                        return f"{total_growth*100:+.1f}% Net Return ({cagr*100:.1f}% Compounded Year-on-Year)"
                    return "Insufficient Long-Term Corporate History"
                
                roi_df = pd.DataFrame({
                    "Target Investment Span": ["🗓️ 1-Year Structural Horizon", "⏳ 5-Year Core Compounding Span", "🏆 10-Year Generational Return Line"],
                    "Performance Output Metrics": [evaluate_cagr(252), evaluate_cagr(1260), evaluate_cagr(2520)]
                })
                st.table(roi_df)
            else:
                st.write("Generational timeline context not available for this ticker registry.")

        # ----------------------------------------------------
        # SECTION 4: LIVE STRUCTURAL CANDLESTICK CHART
        # ----------------------------------------------------
        st.markdown("### 📈 Live Structural Candlestick Framework (1-Year Core Window)")
        chart_figure = go.Figure(data=[go.Candlestick(
            x=df_math.index,
            open=df_math['Open'],
            high=df_math['High'],
            low=df_math['Low'],
            close=df_math['Close'],
            name="Candlestick"
        )])
        chart_figure.update_layout(xaxis_rangeslider_visible=False, template="plotly_dark", margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(chart_figure, use_container_width=True)
        
        # Safe Institutional Disclaimer for commercial readiness
        st.markdown("""
        ---
        ⚠️ **Regulatory Compliance Notice & Disclaimer:** All information rendered on this platform is structured automatically from public API registries and is intended solely for educational, informational, and software testing analytics. This system does not generate personalized investment advisory commands, nor does it constitute an official solicitation to buy or sell securities.
        """)

    except Exception as e:
        st.error(f"Platform core engine failed to process structural analytics. Trace: {e}")





