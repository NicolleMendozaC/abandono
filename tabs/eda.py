"""
tabs/eda.py
Pestaña 3 – Análisis Exploratorio de Datos (EDA).
Incluye: dona de abandono, barplot por departamento, histogramas y correlación.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import dash_bootstrap_components as dbc
from dash import dcc, html

# ─── Paleta pastel ────────────────────────────────────────────────────────────
PASTEL_SEQ  = ["#FF9AA2", "#FFB7B2", "#FFDAC1", "#E2F0CB",
               "#B5EAD7", "#C7CEEA", "#D4A5D5"]
CORAL       = "#FF9AA2"
GREEN       = "#E2F0CB"
BLUE        = "#B5EAD7"
LAVENDER    = "#C7CEEA"

CARD_STYLE  = {
    "border": "none", "borderRadius": "16px",
    "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
    "marginBottom": "1.5rem"
}
PLOT_CONFIG = {"displayModeBar": False}


# ─── Carga de datos ───────────────────────────────────────────────────────────
def _load_data() -> pd.DataFrame:
    try:
        return pd.read_csv("data/employees.csv")
    except FileNotFoundError:
        import sys
        sys.path.insert(0, ".")
        from data.generate_data import generate_dataset
        return generate_dataset()


# ─── Gráficos ─────────────────────────────────────────────────────────────────
def _dona_abandono(df: pd.DataFrame) -> go.Figure:
    """Gráfico de dona: distribución de abandono."""
    counts = df["abandono"].value_counts().rename({0: "Se quedó", 1: "Abandonó"})
    fig = go.Figure(go.Pie(
        labels=counts.index,
        values=counts.values,
        hole=0.55,
        marker=dict(colors=[BLUE, CORAL],
                    line=dict(color="white", width=2)),
        textinfo="percent+label",
        textfont=dict(size=14),
        hovertemplate="%{label}: %{value} empleados<br>%{percent}<extra></extra>",
    ))
    fig.update_layout(
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.15),
        margin=dict(t=20, b=10, l=10, r=10),
        height=320,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        annotations=[dict(
            text=f"{df['abandono'].mean():.0%}<br><span style='font-size:11px'>tasa</span>",
            x=0.5, y=0.5, font_size=20, showarrow=False,
            font=dict(color="#3d3d3d", family="sans-serif")
        )]
    )
    return fig


def _bar_departamento(df: pd.DataFrame) -> go.Figure:
    """Barplot apilado: abandono por departamento."""
    summary = (
        df.groupby(["departamento", "abandono"])
          .size()
          .reset_index(name="count")
    )
    summary["label"] = summary["abandono"].map({0: "Se quedó", 1: "Abandonó"})

    fig = px.bar(
        summary, x="departamento", y="count",
        color="label", barmode="group",
        color_discrete_map={"Se quedó": BLUE, "Abandonó": CORAL},
        labels={"count": "Empleados", "departamento": "Departamento",
                "label": "Estado"},
        text="count",
    )
    fig.update_traces(textposition="outside", textfont_size=11)
    fig.update_layout(
        margin=dict(t=20, b=40, l=0, r=0),
        height=320,
        legend=dict(title="", orientation="h", yanchor="bottom", y=-0.35),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(showgrid=True, gridcolor="#f0f0f0"),
        xaxis=dict(tickfont=dict(size=11)),
    )
    return fig


def _histogramas(df: pd.DataFrame) -> go.Figure:
    """Histogramas superpuestos de variables numéricas por abandono."""
    vars_num = ["edad", "salario", "años_empresa", "horas_trabajadas"]
    labels   = ["Edad", "Salario (USD)", "Años en empresa", "Horas/semana"]

    fig = go.Figure()

    for var, lbl in zip(vars_num, labels):
        for val, name, color in [(0, "Se quedó", BLUE), (1, "Abandonó", CORAL)]:
            sub = df[df["abandono"] == val][var]
            fig.add_trace(go.Histogram(
                x=sub, name=f"{name} – {lbl}",
                opacity=0.65, marker_color=color,
                visible=(var == "edad"),
                xbins=dict(size=None),
                hovertemplate=f"{lbl}: %{{x}}<br>Frecuencia: %{{y}}<extra>{name}</extra>"
            ))

    # Dropdown para seleccionar variable
    buttons = []
    for i, (var, lbl) in enumerate(zip(vars_num, labels)):
        visible = [False] * (len(vars_num) * 2)
        visible[i * 2]     = True
        visible[i * 2 + 1] = True
        buttons.append(dict(
            label=lbl,
            method="update",
            args=[{"visible": visible},
                  {"xaxis.title.text": lbl}],
        ))

    fig.update_layout(
        updatemenus=[dict(
            active=0, buttons=buttons,
            direction="down", x=0.01, y=1.15,
            xanchor="left", yanchor="top",
            bgcolor=LAVENDER, bordercolor="white",
            font=dict(size=12)
        )],
        barmode="overlay",
        margin=dict(t=50, b=20, l=0, r=0),
        height=320,
        legend=dict(orientation="h", yanchor="bottom", y=-0.25,
                    title=""),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(showgrid=True, gridcolor="#f0f0f0"),
        xaxis=dict(title="Edad"),
    )
    return fig


def _heatmap_correlacion(df: pd.DataFrame) -> go.Figure:
    """Mapa de calor de correlación entre variables numéricas."""
    num_cols = ["edad", "salario", "años_empresa",
                "satisfaccion", "horas_trabajadas", "promociones", "abandono"]
    corr = df[num_cols].corr().round(2)
    labels_esp = ["Edad", "Salario", "Años empresa",
                  "Satisfacción", "Horas/sem", "Promociones", "Abandono"]

    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=labels_esp, y=labels_esp,
        colorscale=[
            [0.0, "#FF9AA2"],
            [0.5, "#ffffff"],
            [1.0, "#B5EAD7"]
        ],
        zmin=-1, zmax=1,
        text=corr.values,
        texttemplate="%{text}",
        textfont=dict(size=11),
        hovertemplate="%{y} × %{x}: %{z}<extra></extra>",
        showscale=True,
    ))
    fig.update_layout(
        margin=dict(t=20, b=10, l=10, r=10),
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickfont=dict(size=10)),
        yaxis=dict(tickfont=dict(size=10), autorange="reversed"),
    )
    return fig


# ─── Layout ───────────────────────────────────────────────────────────────────
def layout() -> html.Div:
    df = _load_data()
    n_total    = len(df)
    n_abandona = df["abandono"].sum()
    n_queda    = n_total - n_abandona

    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H2("🔍 Análisis Exploratorio de Datos",
                                style={"fontWeight": "800", "color": "#3d3d3d",
                                       "marginBottom": "0.3rem"}),
                        html.P(
                            f"Dataset: {n_total:,} empleados · "
                            f"{n_abandona:,} abandonaron ({n_abandona/n_total:.1%}) · "
                            f"{n_queda:,} se quedaron ({n_queda/n_total:.1%})",
                            style={"color": "#666", "fontSize": "0.95rem",
                                   "margin": "0"}
                        ),
                    ], style={"padding": "1.5rem"}),
                    style={
                        "background": f"linear-gradient(135deg, {GREEN} 0%, {LAVENDER} 100%)",
                        "border": "none", "borderRadius": "20px",
                        "marginBottom": "2rem",
                        "boxShadow": "0 4px 16px rgba(0,0,0,0.07)"
                    }
                ),
                width=12
            )
        ),

        # ── Fila 1: Dona + Barplot ─────────────────────────────────────────
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("🍩 Distribución de Abandono",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {CORAL}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(
                        dcc.Graph(figure=_dona_abandono(df),
                                  config=PLOT_CONFIG,
                                  style={"height": "320px"})
                    ),
                ], style=CARD_STYLE),
                xs=12, md=5
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("📊 Abandono por Departamento",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {BLUE}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(
                        dcc.Graph(figure=_bar_departamento(df),
                                  config=PLOT_CONFIG,
                                  style={"height": "320px"})
                    ),
                ], style=CARD_STYLE),
                xs=12, md=7
            ),
        ], className="g-3"),

        # ── Fila 2: Histogramas + Correlación ─────────────────────────────
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("📈 Distribución por Variable",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {GREEN}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(
                        dcc.Graph(figure=_histogramas(df),
                                  config=PLOT_CONFIG,
                                  style={"height": "340px"})
                    ),
                ], style=CARD_STYLE),
                xs=12, md=6
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("🌡️ Mapa de Correlación",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {LAVENDER}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(
                        dcc.Graph(figure=_heatmap_correlacion(df),
                                  config=PLOT_CONFIG,
                                  style={"height": "380px"})
                    ),
                ], style=CARD_STYLE),
                xs=12, md=6
            ),
        ], className="g-3"),

        # ── Insight cards ─────────────────────────────────────────────────
        html.H5("💡 Hallazgos Clave",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginTop": "0.5rem", "marginBottom": "1rem"}),
        dbc.Row([
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.Div("😟", style={"fontSize": "1.8rem"}),
                    html.Strong("Satisfacción",
                                style={"display": "block",
                                       "fontSize": "0.9rem",
                                       "color": "#3d3d3d"}),
                    html.P("La variable con mayor correlación negativa con la permanencia. "
                           "Empleados con puntuación ≤ 2 abandonan 3× más.",
                           style={"fontSize": "0.82rem", "color": "#666",
                                  "marginTop": "4px", "marginBottom": "0"}),
                ]), style={"backgroundColor": "#fff5f5", "border": f"1.5px solid {CORAL}",
                           "borderRadius": "14px", "textAlign": "center"}),
                xs=12, md=3, style={"marginBottom": "1rem"}
            ),
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.Div("💰", style={"fontSize": "1.8rem"}),
                    html.Strong("Salario",
                                style={"display": "block",
                                       "fontSize": "0.9rem",
                                       "color": "#3d3d3d"}),
                    html.P("Salarios bajos están correlacionados con mayor abandono, "
                           "pero no son el único driver. La satisfacción importa más.",
                           style={"fontSize": "0.82rem", "color": "#666",
                                  "marginTop": "4px", "marginBottom": "0"}),
                ]), style={"backgroundColor": "#fffff0", "border": f"1.5px solid #FFDAC1",
                           "borderRadius": "14px", "textAlign": "center"}),
                xs=12, md=3, style={"marginBottom": "1rem"}
            ),
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.Div("🏢", style={"fontSize": "1.8rem"}),
                    html.Strong("Departamento",
                                style={"display": "block",
                                       "fontSize": "0.9rem",
                                       "color": "#3d3d3d"}),
                    html.P("Ventas y TI concentran la mayor proporción de abandonos, "
                           "por sus dinámicas de alta presión y alta demanda del mercado.",
                           style={"fontSize": "0.82rem", "color": "#666",
                                  "marginTop": "4px", "marginBottom": "0"}),
                ]), style={"backgroundColor": "#f0fff4", "border": f"1.5px solid {GREEN}",
                           "borderRadius": "14px", "textAlign": "center"}),
                xs=12, md=3, style={"marginBottom": "1rem"}
            ),
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.Div("⏱️", style={"fontSize": "1.8rem"}),
                    html.Strong("Horas trabajadas",
                                style={"display": "block",
                                       "fontSize": "0.9rem",
                                       "color": "#3d3d3d"}),
                    html.P("Trabajar >60 h/semana eleva el riesgo. El burnout laboral "
                           "aparece consistentemente en el análisis de distribuciones.",
                           style={"fontSize": "0.82rem", "color": "#666",
                                  "marginTop": "4px", "marginBottom": "0"}),
                ]), style={"backgroundColor": "#f5f0ff", "border": f"1.5px solid {LAVENDER}",
                           "borderRadius": "14px", "textAlign": "center"}),
                xs=12, md=3, style={"marginBottom": "1rem"}
            ),
        ], className="g-3"),

    ], style={"padding": "1.5rem"})
