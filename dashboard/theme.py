"""
Shared dashboard styling for ITOps360.

Native theme colors are managed by .streamlit/config.toml.
This module provides reusable dashboard styling and
theme-aware colors for custom dashboard components.
"""

import streamlit as st


# --------------------------------------------------
# ACTIVE THEME
# --------------------------------------------------

def get_active_theme():
    """Return the active native Streamlit theme."""

    theme_type = st.context.theme.type

    if theme_type == "dark":
        return "Dark"

    return "Light"


# --------------------------------------------------
# PERFORMANCE CHART COLORS
# --------------------------------------------------

def get_performance_chart_colors():
    """Return CPU, memory, and disk colors for the active theme."""

    if get_active_theme() == "Dark":
        return [
            "#38BDF8",
            "#A78BFA",
            "#34D399"
        ]

    return [
        "#0284C7",
        "#7C3AED",
        "#059669"
    ]


# --------------------------------------------------
# HEALTH STATUS COLORS
# --------------------------------------------------

def get_status_colors():
    """Return theme-aware system health status colors."""

    if get_active_theme() == "Dark":
        return {
            "Healthy": "#22C55E",
            "Warning": "#FBBF24",
            "Critical": "#F87171"
        }

    return {
        "Healthy": "#15803D",
        "Warning": "#B45309",
        "Critical": "#B91C1C"
    }


# --------------------------------------------------
# SHARED DASHBOARD STYLING
# --------------------------------------------------

def apply_dashboard_theme():
    """Apply shared styling without overriding native theme colors."""

    status_colors = get_status_colors()

    st.markdown(
        f"""
        <style>

        /* Main dashboard layout */

        .block-container {{
            padding-top: 4rem;
            padding-bottom: 2rem;
        }}

        /* Dashboard subtitle */

        .dashboard-subtitle {{
            color: inherit;
            opacity: 0.8;
            font-size: 1rem;
            margin-bottom: 1.5rem;
        }}

        /* KPI metric cards */

        [data-testid="stMetric"] {{
            background-color: var(--secondary-background-color);
            border: 1px solid var(--border-color, rgba(128, 128, 128, 0.3));
            padding: 18px;
            border-radius: 12px;
        }}

        /* Metric labels */

        [data-testid="stMetricLabel"] {{
            font-weight: 500;
        }}

        /* Metric values */

        [data-testid="stMetricValue"] {{
            font-weight: 600;
        }}

        /* System health status */

        .status-healthy {{
            color: {status_colors["Healthy"]};
            font-weight: 700;
        }}

        .status-warning {{
            color: {status_colors["Warning"]};
            font-weight: 700;
        }}

        .status-critical {{
            color: {status_colors["Critical"]};
            font-weight: 700;
        }}

        /* Section dividers */

        hr {{
            opacity: 0.5;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
