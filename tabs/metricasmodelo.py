"""
tabs/metricasmodelo.py
Pestaña 4 – Métricas del Modelo: accuracy, precision, recall, F1,
curva ROC y matriz de confusión.
"""

import plotly.graph_objects as go
import dash_bootstrap_components as dbc
from dash import dcc, html

# ─── Paleta pastel ────────────────────────────────────────────────────────────
CORAL    = "#FF9AA2"
YELLOW   = "#FFDAC1"
GREEN    = "#E2F0CB"
BLUE     = "#B5EAD7"
LAVENDER = "#C7CEEA"
PURPLE   = "#D4A5D5"

CARD_STYLE  = {
    "border": "none", "borderRadius": "16px",
    "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
    "marginBottom": "1.5rem"
}
PLOT_CONFIG = {"displayModeBar": False}


# ─── Carga del modelo ─────────────────────────────────────────────────────────
def _load_metrics() -> dict:
    try:
        import sys
        sys.path.insert(0, ".")
        from model.train_model import load_model
        obj = load_model()
        return obj["metrics"]
    except Exception as e:
        return None


# ─── Gráficos ─────────────────────────────────────────────────────────────────
def _gauge(value: float, title: str, color: str) -> go.Figure:
    """Gauge chart para una métrica individual."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=round(value * 100, 1),
        number={"suffix": "%", "font": {"size": 28, "color": "#3d3d3d"}},
        title={"text": title, "font": {"size": 13, "color": "#555"}},
        gauge={
            "axis": {"range": [0, 100], "tickfont": {"size": 10}},
            "bar": {"color": color},
            "bgcolor": "white",
            "borderwidth": 1,
            "bordercolor": "#eee",
            "steps": [
                {"range": [0, 50],  "color": "#f9f9f9"},
                {"range": [50, 75], "color": "#f3f3f3"},
                {"range": [75, 100],"color": "#ececec"},
            ],
        }
    ))
    fig.update_layout(
        margin=dict(t=40, b=10, l=20, r=20),
        height=200,
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def _roc_curve_fig(fpr: list, tpr: list, auc: float) -> go.Figure:
    """Curva ROC con diagonal de referencia."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=fpr, y=tpr,
        mode="lines",
        name=f"Modelo (AUC = {auc:.2f})",
        line=dict(color=CORAL, width=3),
        fill="tozeroy",
        fillcolor="rgba(255,154,162,0.15)",
    ))
    fig.add_trace(go.Scatter(
        x=[0, 1], y=[0, 1],
        mode="lines",
        name="Clasificador aleatorio",
        line=dict(color="#bbb", width=1.5, dash="dash"),
    ))
    fig.update_layout(
        xaxis_title="Tasa de Falsos Positivos (FPR)",
        yaxis_title="Tasa de Verdaderos Positivos (TPR)",
        xaxis=dict(range=[0, 1], gridcolor="#f0f0f0"),
        yaxis=dict(range=[0, 1], gridcolor="#f0f0f0"),
        legend=dict(orientation="h", yanchor="bottom", y=-0.3),
        margin=dict(t=20, b=20, l=50, r=20),
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def _confusion_matrix_fig(cm: list) -> go.Figure:
    """Mapa de calor de la matriz de confusión."""
    labels    = ["Se quedó (0)", "Abandonó (1)"]
    z         = cm
    text      = [[str(val) for val in row] for row in z]

    fig = go.Figure(go.Heatmap(
        z=z,
        x=[f"Pred: {l}" for l in labels],
        y=[f"Real: {l}" for l in labels],
        colorscale=[
            [0.0, "#ffffff"],
            [1.0, BLUE],
        ],
        text=text,
        texttemplate="<b>%{text}</b>",
        textfont=dict(size=22),
        showscale=False,
        hovertemplate="Real: %{y}<br>Predicho: %{x}<br>Count: %{z}<extra></extra>",
    ))
    fig.update_layout(
        margin=dict(t=20, b=10, l=10, r=10),
        height=300,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickfont=dict(size=11)),
        yaxis=dict(tickfont=dict(size=11), autorange="reversed"),
    )
    return fig


# ─── Layout ───────────────────────────────────────────────────────────────────
def layout() -> html.Div:
    metrics = _load_metrics()

    if metrics is None:
        return html.Div(
            dbc.Alert(
                [
                    html.H5("⚠️ Modelo no encontrado"),
                    html.P("Ejecuta primero: python model/train_model.py"),
                ],
                color="warning",
                style={"borderRadius": "14px", "margin": "2rem"}
            )
        )

    acc  = metrics["accuracy"]
    prec = metrics["precision"]
    rec  = metrics["recall"]
    f1   = metrics["f1"]
    auc  = metrics["roc_auc"]
    cm   = metrics["confusion_matrix"]
    fpr  = metrics["roc_curve"]["fpr"]
    tpr  = metrics["roc_curve"]["tpr"]

    # ── Interpretación automática ──────────────────────────────────────────
    def _interp(val: float) -> str:
        if val >= 0.85: return "Excelente 🟢"
        if val >= 0.75: return "Bueno 🟡"
        return "Mejorable 🔴"

    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H2("📐 Métricas del Modelo",
                                style={"fontWeight": "800", "color": "#3d3d3d",
                                       "marginBottom": "0.3rem"}),
                        html.P(
                            f"Regresión Logística · Conjunto de prueba ({metrics['n_test']} muestras) · "
                            f"AUC-ROC: {auc:.2%}",
                            style={"color": "#666", "fontSize": "0.95rem",
                                   "margin": "0"}
                        ),
                    ], style={"padding": "1.5rem"}),
                    style={
                        "background": f"linear-gradient(135deg, {PURPLE} 0%, {LAVENDER} 100%)",
                        "border": "none", "borderRadius": "20px",
                        "marginBottom": "2rem",
                        "boxShadow": "0 4px 16px rgba(0,0,0,0.07)"
                    }
                ),
                width=12
            )
        ),

        # ── Gauges de métricas ────────────────────────────────────────────
        html.H5("🎯 Métricas de Clasificación",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginBottom": "1rem"}),
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardBody(
                        dcc.Graph(figure=_gauge(acc, "Accuracy", CORAL),
                                  config=PLOT_CONFIG)
                    ),
                    dbc.CardFooter(
                        html.Div([
                            html.Span(_interp(acc),
                                      style={"fontWeight": "600",
                                             "fontSize": "0.85rem"}),
                            html.P("Proporción de predicciones correctas sobre el total.",
                                   style={"fontSize": "0.78rem", "color": "#666",
                                          "marginTop": "4px", "marginBottom": "0"}),
                        ]),
                        style={"backgroundColor": "transparent",
                               "borderTop": f"2px solid {CORAL}"}
                    ),
                ], style=CARD_STYLE),
                xs=6, md=3
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody(
                        dcc.Graph(figure=_gauge(prec, "Precision", YELLOW),
                                  config=PLOT_CONFIG)
                    ),
                    dbc.CardFooter(
                        html.Div([
                            html.Span(_interp(prec),
                                      style={"fontWeight": "600",
                                             "fontSize": "0.85rem"}),
                            html.P("De los que predijo como 'abandono', ¿cuántos realmente abandonaron?",
                                   style={"fontSize": "0.78rem", "color": "#666",
                                          "marginTop": "4px", "marginBottom": "0"}),
                        ]),
                        style={"backgroundColor": "transparent",
                               "borderTop": f"2px solid {YELLOW}"}
                    ),
                ], style=CARD_STYLE),
                xs=6, md=3
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody(
                        dcc.Graph(figure=_gauge(rec, "Recall", GREEN),
                                  config=PLOT_CONFIG)
                    ),
                    dbc.CardFooter(
                        html.Div([
                            html.Span(_interp(rec),
                                      style={"fontWeight": "600",
                                             "fontSize": "0.85rem"}),
                            html.P("De todos los que abandonaron, ¿cuántos detectó el modelo?",
                                   style={"fontSize": "0.78rem", "color": "#666",
                                          "marginTop": "4px", "marginBottom": "0"}),
                        ]),
                        style={"backgroundColor": "transparent",
                               "borderTop": f"2px solid {GREEN}"}
                    ),
                ], style=CARD_STYLE),
                xs=6, md=3
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody(
                        dcc.Graph(figure=_gauge(f1, "F1-Score", LAVENDER),
                                  config=PLOT_CONFIG)
                    ),
                    dbc.CardFooter(
                        html.Div([
                            html.Span(_interp(f1),
                                      style={"fontWeight": "600",
                                             "fontSize": "0.85rem"}),
                            html.P("Media armónica entre Precision y Recall. Balanceo entre ambas.",
                                   style={"fontSize": "0.78rem", "color": "#666",
                                          "marginTop": "4px", "marginBottom": "0"}),
                        ]),
                        style={"backgroundColor": "transparent",
                               "borderTop": f"2px solid {LAVENDER}"}
                    ),
                ], style=CARD_STYLE),
                xs=6, md=3
            ),
        ], className="g-3"),

        # ── ROC + Confusión ────────────────────────────────────────────────
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("📈 Curva ROC",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {CORAL}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(
                        dcc.Graph(figure=_roc_curve_fig(fpr, tpr, auc),
                                  config=PLOT_CONFIG,
                                  style={"height": "360px"})
                    ),
                ], style=CARD_STYLE),
                xs=12, md=7
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("🔢 Matriz de Confusión",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {BLUE}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody([
                        dcc.Graph(figure=_confusion_matrix_fig(cm),
                                  config=PLOT_CONFIG,
                                  style={"height": "300px"}),
                        html.Div([
                            html.P("🟩 VP: Correctamente identificados como riesgo de abandono.",
                                   style={"fontSize": "0.78rem", "color": "#555",
                                          "marginBottom": "3px"}),
                            html.P("🟨 FP: Falsa alarma (predicho abandono, se quedó).",
                                   style={"fontSize": "0.78rem", "color": "#555",
                                          "marginBottom": "3px"}),
                            html.P("🟥 FN: Casos de riesgo que el modelo no detectó.",
                                   style={"fontSize": "0.78rem", "color": "#555",
                                          "marginBottom": "0"}),
                        ], style={"paddingTop": "0.5rem",
                                  "borderTop": "1px solid #eee"})
                    ]),
                ], style=CARD_STYLE),
                xs=12, md=5
            ),
        ], className="g-3"),

        # ── Interpretación ────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H6("📌 Interpretación para RRHH",
                                style={"fontWeight": "700", "color": "#3d3d3d",
                                       "marginBottom": "0.6rem"}),
                        dbc.Row([
                            dbc.Col(
                                html.P(
                                    f"Un AUC de {auc:.2f} significa que el modelo tiene "
                                    f"{'alta' if auc > 0.80 else 'moderada'} capacidad de "
                                    "discriminar entre empleados que abandonarán y los que no. "
                                    "En términos prácticos: si tomamos un empleado al azar que "
                                    "abandona y otro que se queda, el modelo asigna mayor "
                                    f"probabilidad de abandono al primero en el {auc:.0%} de los casos.",
                                    style={"fontSize": "0.87rem", "color": "#555",
                                           "lineHeight": "1.6"}
                                ),
                                md=6
                            ),
                            dbc.Col(
                                html.P(
                                    f"El Recall de {rec:.0%} es especialmente relevante en RRHH: "
                                    "indica qué porcentaje de los empleados que efectivamente "
                                    "abandonarán son detectados. Un Recall alto minimiza el costo "
                                    "de 'dejar ir' talento sin intervención. El threshold de decisión "
                                    "puede ajustarse según la tolerancia al riesgo de la organización.",
                                    style={"fontSize": "0.87rem", "color": "#555",
                                           "lineHeight": "1.6"}
                                ),
                                md=6
                            ),
                        ]),
                    ]),
                    style={
                        "border": "none", "borderRadius": "16px",
                        "backgroundColor": "#fafafa",
                        "boxShadow": "0 2px 10px rgba(0,0,0,0.06)"
                    }
                ),
                width=12
            )
        ),

    ], style={"padding": "1.5rem"})
