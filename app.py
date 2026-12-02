import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.title("Mon site d'analyses trading")

paire = st.selectbox("Choisis une paire", ["BTC-USD", "ETH-USD", "EURUSD=X", "GBPUSD=X", "USDJPY=X"])
periode = st.selectbox("Période", ["1mo", "3mo", "6mo", "1y"], index=1)

donnees = yf.download(paire, period=periode, interval="1d")
donnees.columns = donnees.columns.get_level_values(0)
donnees["MM20"] = donnees["Close"].rolling(20).mean()
donnees["MM50"] = donnees["Close"].rolling(50).mean()

graphique = go.Figure(data=[go.Candlestick(
    x=donnees.index,
    open=donnees["Open"],
    high=donnees["High"],
    low=donnees["Low"],
    close=donnees["Close"],
    name=paire
)])
graphique.add_trace(go.Scatter(x=donnees.index, y=donnees["MM20"], name="MM20", line=dict(color="orange")))
graphique.add_trace(go.Scatter(x=donnees.index, y=donnees["MM50"], name="MM50", line=dict(color="blue")))
graphique.update_layout(title=paire, xaxis_rangeslider_visible=False)

st.plotly_chart(graphique, use_container_width=True)
