"""
app.py — Punto de entrada principal del dashboard de Rotación Laboral.

Arquitectura modular: cada pestaña es un módulo independiente en /tabs.
El layout importa la función layout() de cada módulo.
"""

import sys
from pathlib import Path

# ── Asegurar que la raíz del proyecto esté en sys.path ──────────────────────
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import dash
import dash_bootstrap_components as dbc
from dash import dcc, html, Input, Output

# ── Importar layouts de pestañas ─────────────────────────────────────────────
from tabs.contextoproblema import layout as layout_contexto
from tabs.metodologia      import layout as layout_metodologia
from tabs.eda              import layout as layout_eda
from tabs.metricasmodelo   import layout as layout_metricas
from tabs.prediccionmodelo import layout as layout_prediccion

# ── Constantes de diseño ──────────────────────────────────────────────────────
APP_TITLE    = "Employee Attrition Dashboard"
THEME        = dbc.themes.BOOTSTRAP
LAVENDER     = "#C7CEEA"
CORAL        = "#FF9AA2"
BLUE         = "#B5EAD7"

TABS_CONFIG = [
    ("contexto",   "🏠 Contexto",    CORAL),
    ("metodologia","⚙️ Metodología", "#FFDAC1"),
    ("eda",        "🔍 EDA",         "#E2F0CB"),
    ("metricas",   "📐 Métricas",    BLUE),
    ("prediccion", "🔮 Predicción",  LAVENDER),
]


# ── Inicialización de la app ──────────────────────────────────────────────────
app = dash.Dash(
    __name__,
    external_stylesheets=[THEME],
    suppress_callback_exceptions=True,
    title=APP_TITLE,
    meta_tags=[{"name": "viewport",
                "content": "width=device-width, initial-scale=1"}],
)
server = app.server   # Exposición para despliegue con gunicorn/waitress


# ── Navbar ────────────────────────────────────────────────────────────────────
def _navbar() -> dbc.Navbar:
    return dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col(
                    html.Div([
                        html.Span("👥", style={"fontSize": "1.6rem",
                                               "marginRight": "10px"}),
                        html.Span(APP_TITLE, style={
                            "fontWeight": "800", "fontSize": "1.1rem",
                            "color": "#3d3d3d", "letterSpacing": "-0.3px"
                        }),
                    ], style={"display": "flex", "alignItems": "center"}),
                    width="auto"
                ),
                dbc.Col(
                    html.Span("Machine Learning para RRHH",
                              style={
                                  "fontSize": "0.8rem", "color": "#888",
                                  "fontStyle": "italic"
                              }),
                    width="auto", className="ms-auto d-none d-md-block"
                ),
            ], align="center", className="g-0 w-100"),
        ], fluid=True),
        color="white",
        style={
            "borderBottom": f"3px solid {LAVENDER}",
            "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
            "padding": "10px 0",
        },
        sticky="top",
    )


# ── Layout principal ──────────────────────────────────────────────────────────
app.layout = html.Div([
    _navbar(),

    dbc.Container([
        # Tabs de navegación
        dbc.Tabs(
            id="main-tabs",
            active_tab="contexto",
            children=[
                dbc.Tab(
                    label=label,
                    tab_id=tab_id,
                    label_style={"fontWeight": "600", "fontSize": "0.88rem"},
                    active_label_style={
                        "fontWeight": "700",
                        "borderBottom": f"3px solid {color}",
                    },
                )
                for (tab_id, label, color) in TABS_CONFIG
            ],
            style={"marginTop": "1.5rem", "borderBottom": "2px solid #eee"},
        ),

        # Contenedor dinámico donde se renderiza la pestaña activa
        html.Div(
            id="tab-content",
            style={
                "backgroundColor": "#ffffff",
                "borderRadius": "0 16px 16px 16px",
                "minHeight": "80vh",
                "boxShadow": "0 4px 20px rgba(0,0,0,0.06)",
                "marginBottom": "2rem",
            }
        ),
    ], fluid=True, style={"maxWidth": "1400px", "padding": "0 1.5rem"}),

    # Footer
    html.Footer(
        dbc.Container(
            dbc.Row(
                dbc.Col(
                    html.P(
                        [
                            "Employee Attrition Dashboard · Construido con ",
                            html.A("Plotly Dash", href="https://dash.plotly.com",
                                   target="_blank",
                                   style={"color": LAVENDER,
                                          "textDecoration": "none",
                                          "fontWeight": "600"}),
                            " + Scikit-learn"
                        ],
                        style={
                            "textAlign": "center", "color": "#999",
                            "fontSize": "0.8rem", "margin": "0"
                        }
                    ),
                    width=12
                )
            )
        ),
        style={
            "backgroundColor": "white",
            "borderTop": "2px solid #f0f0f0",
            "padding": "16px 0",
        }
    ),
], style={"backgroundColor": "#f7f8fc", "minHeight": "100vh"})


# ── Callback: renderizar pestaña activa ───────────────────────────────────────
@app.callback(
    Output("tab-content", "children"),
    Input("main-tabs",    "active_tab"),
)
def render_tab(active_tab: str) -> html.Div:
    """
    Renderiza el layout correspondiente a la pestaña seleccionada.
    Cada layout() se llama aquí para garantizar datos frescos en EDA y Métricas.
    """
    LAYOUTS = {
        "contexto":   layout_contexto,
        "metodologia": layout_metodologia,
        "eda":        layout_eda,
        "metricas":   layout_metricas,
        "prediccion": layout_prediccion,
    }
    fn = LAYOUTS.get(active_tab, layout_contexto)
    return fn()


# ── Punto de entrada ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=8050)
