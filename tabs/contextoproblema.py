"""
tabs/contextoproblema.py
Pestaña 1 – Contexto del Problema: impacto empresarial de la rotación laboral.
"""

import dash_bootstrap_components as dbc
from dash import html


# ─── Paleta de colores pastel ─────────────────────────────────────────────────
CORAL    = "#FF9AA2"
PEACH    = "#FFB7B2"
YELLOW   = "#FFDAC1"
GREEN    = "#E2F0CB"
BLUE     = "#B5EAD7"
LAVENDER = "#C7CEEA"
PURPLE   = "#D4A5D5"


def _stat_card(value: str, label: str, color: str, icon: str) -> dbc.Col:
    """Tarjeta de estadística con ícono y color de fondo pastel."""
    return dbc.Col(
        dbc.Card(
            dbc.CardBody([
                html.Div(icon, style={
                    "fontSize": "2.2rem", "marginBottom": "6px"
                }),
                html.H3(value, style={
                    "fontWeight": "800", "margin": "0",
                    "color": "#3d3d3d", "fontSize": "1.9rem"
                }),
                html.P(label, style={
                    "margin": "4px 0 0", "fontSize": "0.82rem",
                    "color": "#555", "fontWeight": "500"
                }),
            ], style={"textAlign": "center", "padding": "1.4rem 0.8rem"}),
            style={
                "backgroundColor": color, "border": "none",
                "borderRadius": "16px",
                "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
            }
        ),
        xs=12, sm=6, md=4, lg=2,
        style={"marginBottom": "1rem"}
    )


def _impact_card(title: str, body: str, border_color: str) -> dbc.Col:
    """Tarjeta de impacto empresarial con borde de color."""
    return dbc.Col(
        dbc.Card([
            dbc.CardHeader(
                html.H6(title, className="mb-0",
                        style={"fontWeight": "700", "color": "#3d3d3d"}),
                style={
                    "backgroundColor": "white",
                    "borderBottom": f"3px solid {border_color}",
                    "borderRadius": "16px 16px 0 0",
                }
            ),
            dbc.CardBody(
                html.P(body, style={
                    "fontSize": "0.87rem", "color": "#555",
                    "lineHeight": "1.6", "margin": "0"
                })
            ),
        ], style={
            "border": f"1.5px solid {border_color}",
            "borderRadius": "16px",
            "boxShadow": "0 2px 10px rgba(0,0,0,0.06)",
        }),
        xs=12, md=6, lg=4,
        style={"marginBottom": "1rem"}
    )


def layout() -> html.Div:
    """Retorna el layout completo de la pestaña Contexto del Problema."""
    return html.Div([

        # ── Hero ──────────────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.Div("👥", style={"fontSize": "3rem"}),
                        html.H2(
                            "Rotación Laboral: El Costo Invisible",
                            style={
                                "fontWeight": "800", "color": "#3d3d3d",
                                "marginTop": "0.5rem"
                            }
                        ),
                        html.P(
                            "Cada empleado que abandona la organización arrastra consigo conocimiento, "
                            "relaciones y productividad que raramente aparecen en el balance contable. "
                            "Este dashboard convierte ese costo invisible en inteligencia accionable.",
                            style={
                                "fontSize": "1.05rem", "color": "#666",
                                "maxWidth": "720px", "margin": "0 auto",
                                "lineHeight": "1.7"
                            }
                        ),
                    ], style={"textAlign": "center", "padding": "2.5rem 1.5rem"}),
                    style={
                        "background": f"linear-gradient(135deg, {GREEN} 0%, {BLUE} 100%)",
                        "border": "none", "borderRadius": "20px",
                        "boxShadow": "0 4px 20px rgba(0,0,0,0.08)",
                        "marginBottom": "2rem"
                    }
                ),
                width=12
            )
        ),

        # ── Métricas clave de la industria ────────────────────────────────
        html.H5("📊 Cifras Globales de la Industria",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginBottom": "1rem"}),
        dbc.Row([
            _stat_card("~21%",   "Tasa promedio de rotación voluntaria",      CORAL,    "📉"),
            _stat_card("33%",    "Del salario anual cuesta reemplazar un empleado", YELLOW, "💸"),
            _stat_card("3–6",    "Meses para que un nuevo empleado sea productivo", LAVENDER, "⏱️"),
            _stat_card("53%",    "Abandona por falta de reconocimiento",       PEACH,    "🏅"),
            _stat_card("87%",    "Más satisfechos cuando tienen flexibilidad", GREEN,    "🌿"),
            _stat_card("70%",    "De los casos son prevenibles con datos",     BLUE,     "🎯"),
        ], className="g-3", style={"marginBottom": "2rem"}),

        # ── Impacto empresarial ───────────────────────────────────────────
        html.H5("🏢 Impacto en la Organización",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginBottom": "1rem"}),
        dbc.Row([
            _impact_card(
                "💰 Costo Financiero Directo",
                "Reclutamiento, selección, onboarding y capacitación representan entre el 50% y el "
                "200% del salario anual del puesto vacante. Para roles especializados, el costo "
                "puede superar los 3 salarios anuales completos.",
                CORAL
            ),
            _impact_card(
                "📉 Pérdida de Productividad",
                "Los equipos que pierden miembros clave experimentan caídas del 15–25% en "
                "productividad durante el período de transición. El conocimiento tácito no se "
                "transfiere en documentación y se pierde permanentemente.",
                YELLOW
            ),
            _impact_card(
                "😟 Efecto Cascada en el Equipo",
                "La salida de un colaborador genera incertidumbre y sobrecarga en sus compañeros. "
                "Estudios del MIT muestran que equipos con alta rotación tienen 3× más probabilidad "
                "de perder otro miembro en los 90 días siguientes.",
                LAVENDER
            ),
            _impact_card(
                "🎯 Impacto en Clientes",
                "La rotación en roles de cara al cliente reduce la satisfacción del consumidor en "
                "un promedio de 12 puntos NPS. Las relaciones de largo plazo con clientes dependen "
                "de la continuidad del equipo de servicio.",
                GREEN
            ),
            _impact_card(
                "🌐 Cultura Organizacional",
                "Una tasa de rotación alta erosiona la cultura corporativa, reduce el compromiso "
                "colectivo y deteriora la marca empleadora. Las empresas con alta rotación tienen "
                "dificultades para atraer talento de primer nivel.",
                BLUE
            ),
            _impact_card(
                "🤖 Solución con Machine Learning",
                "Los modelos predictivos permiten identificar con semanas de anticipación qué "
                "empleados tienen mayor riesgo de abandono. Esto habilita intervenciones "
                "personalizadas: conversaciones de retención, ajustes salariales, cambios de rol.",
                PURPLE
            ),
        ], className="g-3", style={"marginBottom": "2rem"}),

        # ── Objetivo del dashboard ────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H5("🎯 Objetivo de Este Dashboard",
                                style={"fontWeight": "700", "color": "#3d3d3d",
                                       "marginBottom": "0.8rem"}),
                        dbc.Row([
                            dbc.Col([
                                html.Div([
                                    html.Span("01", style={
                                        "backgroundColor": CORAL,
                                        "borderRadius": "50%",
                                        "padding": "3px 9px",
                                        "fontWeight": "800",
                                        "marginRight": "8px",
                                        "fontSize": "0.8rem"
                                    }),
                                    html.Span("Analizar patrones en los datos de empleados",
                                              style={"fontSize": "0.9rem"})
                                ], style={"marginBottom": "0.7rem"}),
                                html.Div([
                                    html.Span("02", style={
                                        "backgroundColor": YELLOW,
                                        "borderRadius": "50%",
                                        "padding": "3px 9px",
                                        "fontWeight": "800",
                                        "marginRight": "8px",
                                        "fontSize": "0.8rem"
                                    }),
                                    html.Span("Evaluar un modelo de clasificación supervisada",
                                              style={"fontSize": "0.9rem"})
                                ], style={"marginBottom": "0.7rem"}),
                                html.Div([
                                    html.Span("03", style={
                                        "backgroundColor": GREEN,
                                        "borderRadius": "50%",
                                        "padding": "3px 9px",
                                        "fontWeight": "800",
                                        "marginRight": "8px",
                                        "fontSize": "0.8rem"
                                    }),
                                    html.Span("Predecir la probabilidad de abandono en tiempo real",
                                              style={"fontSize": "0.9rem"})
                                ], style={"marginBottom": "0.7rem"}),
                                html.Div([
                                    html.Span("04", style={
                                        "backgroundColor": LAVENDER,
                                        "borderRadius": "50%",
                                        "padding": "3px 9px",
                                        "fontWeight": "800",
                                        "marginRight": "8px",
                                        "fontSize": "0.8rem"
                                    }),
                                    html.Span("Habilitar decisiones de RRHH basadas en evidencia",
                                              style={"fontSize": "0.9rem"})
                                ]),
                            ], md=6),
                            dbc.Col(
                                html.P(
                                    "Este proyecto integra análisis exploratorio, modelado predictivo "
                                    "y visualización interactiva para construir una herramienta de "
                                    "soporte a decisiones que los equipos de RRHH pueden utilizar "
                                    "de forma autónoma, sin necesidad de conocimientos técnicos previos.",
                                    style={
                                        "color": "#555", "lineHeight": "1.7",
                                        "fontSize": "0.9rem", "borderLeft": f"4px solid {BLUE}",
                                        "paddingLeft": "1rem"
                                    }
                                ),
                                md=6
                            ),
                        ]),
                    ]),
                    style={
                        "border": "none", "borderRadius": "16px",
                        "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
                        "backgroundColor": "#fafafa"
                    }
                ),
                width=12
            )
        ),
    ], style={"padding": "1.5rem"})
