"""Customer Segmentation 3D Visualization page using Plotly."""

from __future__ import annotations

import plotly.graph_objects as go
import streamlit as st

from components.layout import render_top_header
from services.segmentation import CLUSTER_COLORS, load_segmentation_pipeline


def build_3d_cluster_figure(
    df_clustered,
    prediction_result: dict | None = None,
) -> go.Figure:
    """Build an interactive 3D Plotly scatter plot of actual customer segments."""
    fig = go.Figure()

    for cluster_id in sorted(df_clustered["Cluster"].unique()):
        subset = df_clustered[df_clustered["Cluster"] == cluster_id]
        color = CLUSTER_COLORS.get(int(cluster_id), "#10B981")

        customdata = subset[["CustomerID", "Gender"]].to_numpy()
        fig.add_trace(
            go.Scatter3d(
                x=subset["Age"],
                y=subset["Annual Income (k$)"],
                z=subset["Spending Score (1-100)"],
                mode="markers",
                name=f"Segment {int(cluster_id)} ({len(subset)})",
                legendgroup=f"segment_{int(cluster_id)}",
                customdata=customdata,
                marker=dict(
                    size=4.5,
                    color=color,
                    opacity=0.88,
                    line=dict(width=0.4, color="rgba(255, 255, 255, 0.25)"),
                ),
                hovertemplate=(
                    f"<b>Segment {int(cluster_id)}</b><br>"
                    "Customer ID: %{customdata[0]}<br>"
                    "Gender: %{customdata[1]}<br>"
                    "Age: %{x:.0f}<br>"
                    "Annual Income: $%{y:.1f}k<br>"
                    "Spending Score: %{z:.0f}"
                    "<extra></extra>"
                ),
            )
        )

    if prediction_result is not None:
        pred_cluster = int(prediction_result["cluster_id"])
        pred_age = float(prediction_result["age"])
        pred_income = float(prediction_result["annual_income"])
        pred_spending = float(prediction_result["spending_score"])
        pred_gender = str(prediction_result["gender"])

        # Subtle highlight halo around the predicted "You" point
        fig.add_trace(
            go.Scatter3d(
                x=[pred_age],
                y=[pred_income],
                z=[pred_spending],
                mode="markers",
                name="You Halo",
                showlegend=False,
                hoverinfo="skip",
                marker=dict(
                    size=17,
                    color="#FFFFFF",
                    opacity=0.25,
                ),
            )
        )

        # Prominent "You" diamond marker + text label
        fig.add_trace(
            go.Scatter3d(
                x=[pred_age],
                y=[pred_income],
                z=[pred_spending],
                mode="markers+text",
                name=f"You (Segment {pred_cluster})",
                legendgroup="predicted_you",
                text=["You"],
                textposition="top center",
                textfont=dict(
                    color="#FFFFFF",
                    size=14,
                    family="Plus Jakarta Sans, sans-serif",
                ),
                marker=dict(
                    symbol="diamond",
                    size=10,
                    color="#FF4D4F",
                    opacity=1.0,
                    line=dict(width=2, color="#FFFFFF"),
                ),
                hovertemplate=(
                    f"<b>You (Predicted: Segment {pred_cluster})</b><br>"
                    f"Gender: {pred_gender}<br>"
                    "Age: %{x:.0f}<br>"
                    "Annual Income: $%{y:.1f}k<br>"
                    "Spending Score: %{z:.0f}"
                    "<extra></extra>"
                ),
            )
        )

    axis_style = dict(
        backgroundcolor="#111C2A",
        gridcolor="rgba(148, 163, 184, 0.22)",
        zerolinecolor="rgba(148, 163, 184, 0.32)",
        showbackground=True,
        title_font=dict(color="#E2E8F0", size=13),
        tickfont=dict(color="#94A3B8", size=11),
    )

    fig.update_layout(
        height=600,
        margin=dict(l=10, r=10, t=20, b=10),
        paper_bgcolor="#0E1722",
        plot_bgcolor="#0E1722",
        dragmode="orbit",
        legend=dict(
            title=dict(
                text="<b>Customer Segments</b>",
                font=dict(color="#F8FAFC", size=13),
            ),
            bgcolor="rgba(18, 29, 43, 0.88)",
            bordercolor="rgba(148, 163, 184, 0.25)",
            borderwidth=1,
            font=dict(color="#E2E8F0", size=12),
            itemsizing="constant",
            x=0.82,
            y=0.88,
            xanchor="left",
            yanchor="top",
        ),
        scene=dict(
            bgcolor="#0E1722",
            xaxis=dict(title="Age", **axis_style),
            yaxis=dict(title="Annual Income (k$)", **axis_style),
            zaxis=dict(title="Spending Score (1–100)", **axis_style),
            camera=dict(eye=dict(x=1.55, y=1.55, z=0.95)),
            aspectmode="cube",
        ),
        hoverlabel=dict(
            bgcolor="#162231",
            bordercolor="#334155",
            font=dict(color="#F8FAFC", size=12),
        ),
    )

    return fig


def render_visualization_page() -> None:
    """Render the Customer Segmentation – 3D View page."""
    render_top_header()

    st.html(
        """
        <div class="viz-heading-row">
            <span class="icon-svg page-icon--cube"></span>
            <h1>Customer Segmentation – 3D View</h1>
        </div>
        """
    )

    bundle = load_segmentation_pipeline()
    df_clustered = bundle["df_clustered"]
    prediction_result = st.session_state.get("prediction_result")
    fig = build_3d_cluster_figure(df_clustered, prediction_result=prediction_result)

    if prediction_result is not None:
        st.caption(
            f"Showing your predicted position (**You** — **Segment {prediction_result['cluster_id']}**: "
            f"{prediction_result['gender']}, Age {prediction_result['age']}, "
            f"Annual Income {prediction_result['annual_income']:.1f} k$, "
            f"Spending Score {prediction_result['spending_score']}) in the 3D cluster space."
        )

    with st.container(key="viz_chart_card", border=True):
        st.plotly_chart(
            fig,
            width="stretch",
            theme=None,
            config={
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True,
            },
        )


render_visualization_page()
