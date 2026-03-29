import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random
import math

# Config
st.set_page_config(page_title="Bundesliga Pro Analytics", page_icon="⚽", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #0e1117; }
    .main-header { 
        font-size: 2.5rem; font-weight: 800; 
        background: linear-gradient(90deg, #e30613, #ff6b6b);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .sub-header { color: #888; font-size: 1rem; margin-top: -10px; }
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border: 1px solid #2a2a4a; border-radius: 12px;
        padding: 20px; text-align: center;
    }
    .metric-value { font-size: 2.5rem; font-weight: 800; color: #e30613; }
    .metric-label { font-size: 0.85rem; color: #888; text-transform: uppercase; letter-spacing: 2px; }
    .section-title { 
        font-size: 1.3rem; font-weight: 700; color: #e0e0e0;
        border-left: 4px solid #e30613; padding-left: 12px; margin: 20px 0 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">⚽ BUNDESLIGA ANALYTICS</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Professional Match & Performance Analytics — Saison 2024/25 — Spieltag 20</p>', unsafe_allow_html=True)
st.markdown("---")

# Data
random.seed(42)
teams = ["FC Bayern München", "Bayer 04 Leverkusen", "Borussia Dortmund", "RB Leipzig",
         "VfB Stuttgart", "Eintracht Frankfurt", "SC Freiburg", "VfL Wolfsburg",
         "1. FC Union Berlin", "TSG 1899 Hoffenheim", "SV Werder Bremen", "1. FSV Mainz 05",
         "FC Augsburg", "Borussia Mönchengladbach", "1. FC Heidenheim", "VfL Bochum",
         "1. FC Köln", "SV Darmstadt 98"]

colors = {
    "FC Bayern München": "#DC052D", "Bayer 04 Leverkusen": "#E32221",
    "Borussia Dortmund": "#FDE100", "RB Leipzig": "#DD0741",
    "VfB Stuttgart": "#E32219", "Eintracht Frankfurt": "#E1000F",
    "SC Freiburg": "#1A1A1A", "VfL Wolfsburg": "#65B32E",
    "1. FC Union Berlin": "#EB1923", "TSG 1899 Hoffenheim": "#1961B5",
    "SV Werder Bremen": "#1D9053", "1. FSV Mainz 05": "#ED1C24",
    "FC Augsburg": "#BA3733", "Borussia Mönchengladbach": "#1A1A1A",
    "1. FC Heidenheim": "#E30613", "VfL Bochum": "#005BA0",
    "1. FC Köln": "#EC1C24", "SV Darmstadt 98": "#004E9E"
}

n = len(teams)
wins = sorted([random.randint(3, 16) for _ in range(n)], reverse=True)
draws = [random.randint(1, 6) for _ in range(n)]
losses = [20 - wins[i] - draws[i] if 20 - wins[i] - draws[i] > 0 else random.randint(1,3) for i in range(n)]
goals_for = sorted([random.randint(15, 65) for _ in range(n)], reverse=True)
goals_against = [random.randint(12, 55) for _ in range(n)]
xg = [round(gf * random.uniform(0.85, 1.15), 1) for gf in goals_for]
possession = [round(random.uniform(42, 68), 1) for _ in range(n)]
points = [w*3 + d for w, d in zip(wins, draws)]

df = pd.DataFrame({
    "Verein": teams, "Sp": 20, "S": wins, "U": draws, "N": losses,
    "Tore": goals_for, "Gegen": goals_against, 
    "Diff": [gf - ga for gf, ga in zip(goals_for, goals_against)],
    "xG": xg, "Ballbesitz %": possession, "Pkt": points
}).sort_values("Pkt", ascending=False).reset_index(drop=True)
df.index += 1

# KPI Cards
st.markdown('<p class="section-title">📊 Saison-Übersicht</p>', unsafe_allow_html=True)
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{df["Tore"].sum()}</div><div class="metric-label">Tore gesamt</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{df["Tore"].sum()/180:.1f}</div><div class="metric-label">⌀ Tore pro Spiel</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{df.iloc[0]["Verein"].split()[-1]}</div><div class="metric-label">Tabellenführer</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{df.iloc[0]["Pkt"]}</div><div class="metric-label">Höchste Punktzahl</div></div>', unsafe_allow_html=True)

st.markdown("")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["🏆 Tabelle", "📈 Statistiken", "🎯 Spieler-Analyse", "⚔️ Team-Vergleich"])

with tab1:
    st.markdown('<p class="section-title">Bundesliga-Tabelle</p>', unsafe_allow_html=True)
    st.dataframe(
        df.style.background_gradient(subset=["Pkt"], cmap="RdYlGn")
              .background_gradient(subset=["Diff"], cmap="RdYlGn")
              .format({"Ballbesitz %": "{:.1f}%", "xG": "{:.1f}"}),
        use_container_width=True, height=670
    )

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<p class="section-title">Punkte-Verteilung</p>', unsafe_allow_html=True)
        fig_pts = px.bar(df, x="Verein", y="Pkt", 
                        color="Pkt", color_continuous_scale=["#1a1a2e", "#e30613"],
                        template="plotly_dark")
        fig_pts.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            xaxis_tickangle=-45, showlegend=False, height=400,
            margin=dict(l=20, r=20, t=20, b=80)
        )
        st.plotly_chart(fig_pts, use_container_width=True)
    
    with col2:
        st.markdown('<p class="section-title">xG vs. Tatsächliche Tore</p>', unsafe_allow_html=True)
        fig_xg = go.Figure()
        fig_xg.add_trace(go.Scatter(
            x=df["xG"], y=df["Tore"], mode="markers+text",
            text=df["Verein"].apply(lambda x: x.split()[-1]),
            textposition="top center", textfont=dict(size=9, color="#aaa"),
            marker=dict(size=12, color="#e30613", line=dict(width=1, color="#fff")),
            name="Teams"
        ))
        fig_xg.add_trace(go.Scatter(
            x=[df["xG"].min()-2, df["xG"].max()+2],
            y=[df["xG"].min()-2, df["xG"].max()+2],
            mode="lines", line=dict(dash="dash", color="#444"), name="xG = Tore"
        ))
        fig_xg.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            template="plotly_dark", height=400, showlegend=False,
            xaxis_title="Expected Goals (xG)", yaxis_title="Tatsächliche Tore",
            margin=dict(l=20, r=20, t=20, b=40)
        )
        st.plotly_chart(fig_xg, use_container_width=True)
    
    col3, col4 = st.columns(2)
    with col3:
        st.markdown('<p class="section-title">Ballbesitz vs. Punkte</p>', unsafe_allow_html=True)
        fig_poss = px.scatter(df, x="Ballbesitz %", y="Pkt", size="Tore",
                             color="Pkt", color_continuous_scale=["#1a1a2e", "#e30613"],
                             hover_name="Verein", template="plotly_dark", height=400)
        fig_poss.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                              margin=dict(l=20, r=20, t=20, b=40))
        st.plotly_chart(fig_poss, use_container_width=True)
    
    with col4:
        st.markdown('<p class="section-title">Tordifferenz</p>', unsafe_allow_html=True)
        df_sorted = df.sort_values("Diff", ascending=True)
        fig_diff = px.bar(df_sorted, x="Diff", y="Verein", orientation="h",
                         color="Diff", color_continuous_scale=["#e30613", "#1a1a2e", "#65B32E"],
                         template="plotly_dark", height=500)
        fig_diff.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                              showlegend=False, margin=dict(l=20, r=20, t=20, b=40))
        st.plotly_chart(fig_diff, use_container_width=True)

with tab3:
    st.markdown('<p class="section-title">Top-Spieler Radar</p>', unsafe_allow_html=True)
    
    players = {
        "Harry Kane": {"Pace": 72, "Shooting": 95, "Passing": 82, "Dribbling": 80, "Defending": 42, "Physical": 78},
        "Florian Wirtz": {"Pace": 80, "Shooting": 78, "Passing": 88, "Dribbling": 92, "Defending": 35, "Physical": 58},
        "Jamal Musiala": {"Pace": 82, "Shooting": 76, "Passing": 84, "Dribbling": 94, "Defending": 30, "Physical": 62},
        "Xavi Simons": {"Pace": 85, "Shooting": 74, "Passing": 80, "Dribbling": 88, "Defending": 32, "Physical": 65},
        "Loïs Openda": {"Pace": 93, "Shooting": 82, "Passing": 68, "Dribbling": 84, "Defending": 28, "Physical": 72},
    }
    
    selected_players = st.multiselect("Spieler auswählen:", list(players.keys()), default=["Harry Kane", "Florian Wirtz"])
    
    if selected_players:
        fig_radar = go.Figure()
        radar_colors = ["#e30613", "#4fc3f7", "#66bb6a", "#ffa726", "#ab47bc"]
        for i, player in enumerate(selected_players):
            stats = players[player]
            categories = list(stats.keys())
            values = list(stats.values())
            values.append(values[0])
            categories.append(categories[0])
            
            fig_radar.add_trace(go.Scatterpolar(
                r=values, theta=categories, fill="toself",
                name=player, line=dict(color=radar_colors[i % len(radar_colors)]),
                fillcolor=f"rgba({int(radar_colors[i % len(radar_colors)][1:3], 16)},{int(radar_colors[i % len(radar_colors)][3:5], 16)},{int(radar_colors[i % len(radar_colors)][5:7], 16)},0.15)"
            ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100], gridcolor="#333"),
                      angularaxis=dict(gridcolor="#333")),
            template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)", height=500,
            font=dict(color="#e0e0e0"), showlegend=True,
            legend=dict(x=0.85, y=1.15)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

with tab4:
    st.markdown('<p class="section-title">Team-Vergleich</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        team1 = st.selectbox("Team 1:", df["Verein"].tolist(), index=0)
    with col2:
        team2 = st.selectbox("Team 2:", df["Verein"].tolist(), index=2)
    
    t1 = df[df["Verein"] == team1].iloc[0]
    t2 = df[df["Verein"] == team2].iloc[0]
    
    categories = ["Punkte", "Tore", "xG", "Ballbesitz", "Siege"]
    t1_vals = [t1["Pkt"], t1["Tore"], t1["xG"], t1["Ballbesitz %"], t1["S"]]
    t2_vals = [t2["Pkt"], t2["Tore"], t2["xG"], t2["Ballbesitz %"], t2["S"]]
    
    # Normalize to 0-100 for comparison
    max_vals = [max(t1_vals[i], t2_vals[i]) for i in range(len(categories))]
    t1_norm = [v/m*100 if m > 0 else 0 for v, m in zip(t1_vals, max_vals)]
    t2_norm = [v/m*100 if m > 0 else 0 for v, m in zip(t2_vals, max_vals)]
    
    fig_comp = go.Figure()
    fig_comp.add_trace(go.Bar(name=team1.split()[-1], x=categories, y=t1_norm,
                             marker_color="#e30613", text=[f"{v:.0f}" for v in t1_vals],
                             textposition="outside", textfont=dict(color="#e30613")))
    fig_comp.add_trace(go.Bar(name=team2.split()[-1], x=categories, y=t2_norm,
                             marker_color="#4fc3f7", text=[f"{v:.0f}" for v in t2_vals],
                             textposition="outside", textfont=dict(color="#4fc3f7")))
    fig_comp.update_layout(
        barmode="group", template="plotly_dark", height=400,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(visible=False), margin=dict(l=20, r=20, t=20, b=40)
    )
    st.plotly_chart(fig_comp, use_container_width=True)

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align:center; color:#555; font-size:0.8rem;">'
    'Built by Francois 🦾 | Mockup mit Zufallsdaten | Powered by Streamlit & Plotly</p>',
    unsafe_allow_html=True
)
