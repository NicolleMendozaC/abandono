"""
tabs/prediccionmodelo.py
Pestaña 5 – Predicción en Tiempo Real: formulario interactivo que carga
model.pkl y devuelve la probabilidad de abandono del empleado ingresado.
"""

import pandas as pd
import plotly.graph_objects as go
import dash_bootstrap_components as dbc
from dash import dcc, html, Input, Output, callback, State

# ─── Paleta pastel ────────────────────────────────────────────────────────────
CORAL    = "#FF9AA2"
YELLOW   = "#FFDAC1"
GREEN    = "#E2F0CB"
BLUE     = "#B5EAD7"
LAVENDER = "#C7CEEA"
PURPLE   = "#D4A5D5"

DEPARTAMENTOS = ["Ventas", "TI", "RRHH", "Finanzas", "Operaciones", "Marketing"]

FORM_LABEL_STYLE = {
    "fontWeight": "600", "fontSize": "0.85rem",
    "color": "#3d3d3d", "marginBottom": "4px"
}
INPUT_STYLE = {
    "borderRadius": "10px", "border": "1.5px solid #e0e0e0",
    "fontSize": "0.9rem", "padding": "8px 12px",
    "backgroundColor": "#fafafa",
}


# ─── Carga del modelo (singletons) ────────────────────────────────────────────
def _get_pipeline():
    """Carga el pipeline desde model.pkl (singleton en este módulo)."""
    import sys
    sys.path.insert(0, ".")
    from model.train_model import load_model
    obj = load_model()
    return obj["pipeline"]


# ─── Gauge de probabilidad ────────────────────────────────────────────────────
def _prob_gauge(prob: float) -> go.Figure:
    """Velocímetro de probabilidad de abandono."""
    if prob < 0.35:
        color = "#B5EAD7"   # verde pastel → bajo riesgo
    elif prob < 0.65:
        color = "#FFDAC1"   # amarillo pastel → riesgo medio
    else:
        color = "#FF9AA2"   # rojo pastel → alto riesgo

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=round(prob * 100, 1),
        number={"suffix": "%", "font": {"size": 42, "color": "#3d3d3d"}},
        delta={"reference": 25, "valueformat": ".1f",
               "increasing": {"color": CORAL},
               "decreasing": {"color": GREEN}},
        title={"text": "Probabilidad de Abandono",
               "font": {"size": 15, "color": "#555"}},
        gauge={
            "axis": {"range": [0, 100], "tickfont": {"size": 11}},
            "bar": {"color": color, "thickness": 0.3},
            "bgcolor": "white",
            "borderwidth": 1,
            "bordercolor": "#eee",
            "steps": [
                {"range": [0,  35], "color": "#f0fff4"},
                {"range": [35, 65], "color": "#fffff0"},
                {"range": [65, 100], "color": "#fff5f5"},
            ],
            "threshold": {
                "line": {"color": "#999", "width": 2},
                "thickness": 0.75,
                "value": 50,
            },
        }
    ))
    fig.update_layout(
        margin=dict(t=60, b=20, l=30, r=30),
        height=300,
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig


# ─── Formulario de entrada ────────────────────────────────────────────────────
def _form() -> dbc.Card:
    """Tarjeta con el formulario de datos del empleado."""
    return dbc.Card([
        dbc.CardHeader(
            html.H6("📋 Datos del Empleado",
                    className="mb-0",
                    style={"fontWeight": "700", "color": "#3d3d3d"}),
            style={"backgroundColor": "white",
                   "borderBottom": f"3px solid {LAVENDER}",
                   "borderRadius": "16px 16px 0 0"}
        ),
        dbc.CardBody([
            dbc.Row([
                # Edad
                dbc.Col([
                    html.Label("👤 Edad", style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-edad", min=22, max=60, step=1, value=35,
                        marks={22: "22", 35: "35", 50: "50", 60: "60"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),

                # Salario
                dbc.Col([
                    html.Label("💰 Salario mensual (USD)", style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-salario", min=1200, max=12000, step=100, value=3000,
                        marks={1200: "1.2k", 4000: "4k", 8000: "8k", 12000: "12k"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),
            ]),

            dbc.Row([
                # Años empresa
                dbc.Col([
                    html.Label("🏢 Años en la empresa", style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-años", min=0, max=35, step=1, value=3,
                        marks={0: "0", 10: "10", 20: "20", 35: "35"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),

                # Horas trabajadas
                dbc.Col([
                    html.Label("⏱️ Horas trabajadas por semana", style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-horas", min=30, max=75, step=1, value=45,
                        marks={30: "30", 45: "45", 60: "60", 75: "75"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),
            ]),

            dbc.Row([
                # Satisfacción
                dbc.Col([
                    html.Label("😊 Nivel de satisfacción laboral (1–5)",
                               style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-satisfaccion", min=1, max=5, step=1, value=3,
                        marks={1: "1 😞", 2: "2", 3: "3 😐", 4: "4", 5: "5 😄"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),

                # Promociones
                dbc.Col([
                    html.Label("🏅 Número de promociones recibidas",
                               style=FORM_LABEL_STYLE),
                    dcc.Slider(
                        id="pred-promociones", min=0, max=3, step=1, value=0,
                        marks={0: "0", 1: "1", 2: "2", 3: "3"},
                        tooltip={"placement": "bottom", "always_visible": True},
                    ),
                ], xs=12, md=6, style={"marginBottom": "1.2rem"}),
            ]),

            dbc.Row([
                # Departamento
                dbc.Col([
                    html.Label("🏗️ Departamento", style=FORM_LABEL_STYLE),
                    dcc.Dropdown(
                        id="pred-departamento",
                        options=[{"label": d, "value": d} for d in DEPARTAMENTOS],
                        value="Ventas",
                        clearable=False,
                        style=INPUT_STYLE,
                    ),
                ], xs=12, md=6, style={"marginBottom": "1rem"}),

                # Botón predecir
                dbc.Col(
                    dbc.Button(
                        [html.Span("🔮", style={"marginRight": "6px"}),
                         "Predecir riesgo"],
                        id="btn-predecir",
                        color="primary",
                        style={
                            "width": "100%", "borderRadius": "12px",
                            "backgroundColor": LAVENDER, "border": "none",
                            "color": "#3d3d3d", "fontWeight": "700",
                            "padding": "12px", "fontSize": "1rem",
                            "marginTop": "24px",
                            "boxShadow": "0 2px 8px rgba(0,0,0,0.12)",
                            "transition": "transform 0.15s",
                        }
                    ),
                    xs=12, md=6
                ),
            ]),
        ]),
    ], style={
        "border": "none", "borderRadius": "16px",
        "boxShadow": "0 2px 14px rgba(0,0,0,0.08)",
    })


# ─── Layout ───────────────────────────────────────────────────────────────────
def layout() -> html.Div:
    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H2("🔮 Predicción en Tiempo Real",
                                style={"fontWeight": "800", "color": "#3d3d3d",
                                       "marginBottom": "0.3rem"}),
                        html.P(
                            "Ingresa las características de un empleado para obtener "
                            "su probabilidad de abandono calculada por el modelo.",
                            style={"color": "#666", "fontSize": "0.95rem",
                                   "margin": "0"}
                        ),
                    ], style={"padding": "1.5rem"}),
                    style={
                        "background": f"linear-gradient(135deg, {CORAL} 0%, {PURPLE} 100%)",
                        "border": "none", "borderRadius": "20px",
                        "marginBottom": "2rem",
                        "boxShadow": "0 4px 16px rgba(0,0,0,0.07)"
                    }
                ),
                width=12
            )
        ),

        # ── Contenido principal ────────────────────────────────────────────
        dbc.Row([
            # Formulario
            dbc.Col(_form(), xs=12, md=7),

            # Panel de resultado
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("📊 Resultado",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {CORAL}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody([
                        # Gauge (se actualiza por callback)
                        dcc.Graph(
                            id="gauge-prediccion",
                            config={"displayModeBar": False},
                            style={"height": "300px"},
                        ),
                        # Badge de nivel de riesgo
                        html.Div(id="badge-riesgo",
                                 style={"textAlign": "center",
                                        "marginTop": "0.5rem"}),
                        # Recomendación
                        html.Div(id="recomendacion",
                                 style={"marginTop": "1rem"}),
                    ]),
                ], style={
                    "border": "none", "borderRadius": "16px",
                    "boxShadow": "0 2px 14px rgba(0,0,0,0.08)",
                    "marginBottom": "1rem"
                }),

                # Desglose de factores
                dbc.Card([
                    dbc.CardHeader(
                        html.H6("📌 Factores de Riesgo",
                                className="mb-0",
                                style={"fontWeight": "700", "color": "#3d3d3d"}),
                        style={"backgroundColor": "white",
                               "borderBottom": f"3px solid {YELLOW}",
                               "borderRadius": "16px 16px 0 0"}
                    ),
                    dbc.CardBody(html.Div(id="factores-riesgo")),
                ], style={
                    "border": "none", "borderRadius": "16px",
                    "boxShadow": "0 2px 14px rgba(0,0,0,0.08)",
                }),
            ], xs=12, md=5),
        ], className="g-3"),

        # Mensaje de estado inicial
        html.Div(id="pred-status", style={"marginTop": "1rem"}),

    ], style={"padding": "1.5rem"})


# ─── Callbacks ────────────────────────────────────────────────────────────────
@callback(
    Output("gauge-prediccion",  "figure"),
    Output("badge-riesgo",      "children"),
    Output("recomendacion",     "children"),
    Output("factores-riesgo",   "children"),
    Input("btn-predecir",       "n_clicks"),
    State("pred-edad",          "value"),
    State("pred-salario",       "value"),
    State("pred-años",          "value"),
    State("pred-departamento",  "value"),
    State("pred-satisfaccion",  "value"),
    State("pred-horas",         "value"),
    State("pred-promociones",   "value"),
    prevent_initial_call=False,
)
def predecir(n_clicks, edad, salario, años, depto, satisf, horas, promos):
    """Ejecuta la predicción y actualiza todos los componentes de resultado."""

    # Valores por defecto antes de que el usuario haga clic
    edad    = edad    or 35
    salario = salario or 3000
    años    = años    or 3
    depto   = depto   or "Ventas"
    satisf  = satisf  or 3
    horas   = horas   or 45
    promos  = promos  or 0

    # Construir DataFrame de entrada
    entrada = pd.DataFrame([{
        "edad":             edad,
        "salario":          salario,
        "años_empresa":     años,
        "departamento":     depto,
        "satisfaccion":     satisf,
        "horas_trabajadas": horas,
        "promociones":      promos,
    }])

    # Obtener probabilidad del modelo
    try:
        pipeline = _get_pipeline()
        prob = float(pipeline.predict_proba(entrada)[0][1])
    except Exception as e:
        empty_fig = go.Figure()
        return empty_fig, \
               dbc.Alert(f"Error cargando el modelo: {e}", color="danger"), \
               None, None

    # ── Gauge ──────────────────────────────────────────────────────────────
    fig = _prob_gauge(prob)

    # ── Badge de riesgo ────────────────────────────────────────────────────
    if prob < 0.35:
        badge_color = GREEN
        badge_text  = "🟢 Riesgo BAJO"
    elif prob < 0.65:
        badge_color = YELLOW
        badge_text  = "🟡 Riesgo MODERADO"
    else:
        badge_color = CORAL
        badge_text  = "🔴 Riesgo ALTO"

    badge = html.Span(badge_text, style={
        "backgroundColor": badge_color, "color": "#3d3d3d",
        "padding": "6px 18px", "borderRadius": "20px",
        "fontWeight": "700", "fontSize": "1rem",
        "boxShadow": "0 2px 6px rgba(0,0,0,0.1)"
    })

    # ── Recomendación ──────────────────────────────────────────────────────
    if prob < 0.35:
        rec_text = ("El empleado muestra bajo riesgo de abandono. "
                    "Continuar con seguimiento estándar y planes de desarrollo "
                    "para mantener su satisfacción alta.")
        rec_color = "#f0fff4"
        rec_border = GREEN
    elif prob < 0.65:
        rec_text = ("Riesgo moderado detectado. Se recomienda una conversación "
                    "de check-in con el manager directo, revisar carga de trabajo "
                    "y explorar oportunidades de crecimiento interno.")
        rec_color = "#fffff0"
        rec_border = YELLOW
    else:
        rec_text = ("⚠️ Riesgo elevado. Priorizar una reunión de retención "
                    "con RRHH. Evaluar ajuste salarial, cambio de rol o "
                    "plan de desarrollo individualizado con urgencia.")
        rec_color = "#fff5f5"
        rec_border = CORAL

    recomendacion = dbc.Alert(
        rec_text,
        style={
            "backgroundColor": rec_color,
            "border": f"1.5px solid {rec_border}",
            "borderRadius": "12px", "fontSize": "0.87rem",
            "color": "#444", "lineHeight": "1.6"
        }
    )

    # ── Factores de riesgo ─────────────────────────────────────────────────
    factores = []
    if satisf <= 2:
        factores.append(("😟 Baja satisfacción laboral", CORAL, "Alto impacto"))
    if horas > 55:
        factores.append(("⏱️ Exceso de horas semanales", YELLOW, "Impacto moderado"))
    if salario < 2000:
        factores.append(("💸 Salario por debajo del promedio", CORAL, "Alto impacto"))
    if años < 2:
        factores.append(("🆕 Empleado reciente (< 2 años)", YELLOW, "Impacto moderado"))
    if promos == 0:
        factores.append(("📉 Sin ascensos registrados", LAVENDER, "Impacto bajo"))
    if depto in ["Ventas", "TI"]:
        factores.append((f"🏢 Departamento {depto} (alta rotación histórica)",
                         LAVENDER, "Contexto"))
    if not factores:
        factores.append(("✅ No se detectaron factores de riesgo significativos",
                         GREEN, ""))

    items = []
    for (texto, color, nivel) in factores:
        items.append(
            html.Div([
                html.Span(texto, style={
                    "fontSize": "0.85rem", "fontWeight": "600",
                    "color": "#3d3d3d"
                }),
                html.Span(nivel, style={
                    "backgroundColor": color,
                    "fontSize": "0.73rem",
                    "padding": "2px 10px",
                    "borderRadius": "10px",
                    "marginLeft": "8px",
                    "color": "#3d3d3d",
                    "fontWeight": "500"
                }) if nivel else None,
            ], style={
                "padding": "8px 12px",
                "backgroundColor": "#fafafa",
                "borderRadius": "10px",
                "border": f"1px solid {color}",
                "marginBottom": "6px",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between"
            })
        )

    return fig, badge, recomendacion, html.Div(items)
