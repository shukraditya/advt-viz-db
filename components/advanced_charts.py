import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

def create_heatmap_correlation(data):
    """Create a correlation heatmap"""
    numeric_data = data.select_dtypes(include=[np.number])
    corr_matrix = numeric_data.corr()

    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        title="Correlation Heatmap",
        color_continuous_scale="RdBu"
    )

    fig.update_layout(height=500)
    return fig

def create_3d_scatter(data):
    """Create a 3D scatter plot"""
    if len(data.select_dtypes(include=[np.number]).columns) >= 3:
        numeric_cols = data.select_dtypes(include=[np.number]).columns[:3]

        fig = px.scatter_3d(
            data,
            x=numeric_cols[0],
            y=numeric_cols[1],
            z=numeric_cols[2],
            title="3D Scatter Plot",
            height=600
        )

        return fig
    else:
        st.error("Need at least 3 numeric columns for 3D scatter plot")
        return None

def create_animated_chart(data):
    """Create an animated chart if time column exists"""
    if 'date' in data.columns:
        data_copy = data.copy()
        data_copy['month'] = pd.to_datetime(data_copy['date']).dt.to_period('M').astype(str)

        numeric_cols = data_copy.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) >= 2:
            fig = px.scatter(
                data_copy,
                x=numeric_cols[0],
                y=numeric_cols[1],
                animation_frame="month",
                title="Animated Time Series",
                height=500
            )
            return fig

    st.info("No suitable data for animated chart (need date column and numeric data)")
    return None

def create_sunburst_chart(category_data):
    """Create a sunburst chart for hierarchical data"""
    # Create hierarchical structure
    expanded_data = []
    for _, row in category_data.iterrows():
        expanded_data.append({
            'category': row['category'],
            'subcategory': f"{row['category']} - A",
            'value': row['value'] * 0.6
        })
        expanded_data.append({
            'category': row['category'],
            'subcategory': f"{row['category']} - B",
            'value': row['value'] * 0.4
        })

    expanded_df = pd.DataFrame(expanded_data)

    fig = px.sunburst(
        expanded_df,
        path=['category', 'subcategory'],
        values='value',
        title="Hierarchical Data Sunburst"
    )

    fig.update_layout(height=500)
    return fig

def create_waterfall_chart(data):
    """Create a waterfall chart"""
    if 'date' in data.columns and len(data) > 1:
        # Calculate changes
        changes = data['revenue'].diff().fillna(data['revenue'].iloc[0])

        # Sample monthly changes for demonstration
        monthly_changes = changes.groupby(pd.to_datetime(data['date']).dt.to_period('M')).sum()

        fig = go.Figure(go.Waterfall(
            name="Revenue Changes",
            orientation="v",
            measure=["absolute"] + ["relative"] * (len(monthly_changes) - 1),
            x=[str(period) for period in monthly_changes.index],
            text=[f"${val:,.0f}" for val in monthly_changes.values],
            y=monthly_changes.values,
            connector={"line": {"color": "rgb(63, 63, 63)"}},
        ))

        fig.update_layout(
            title="Revenue Waterfall Chart",
            showlegend=False,
            height=400
        )

        return fig

    st.info("No suitable data for waterfall chart (need time series revenue data)")
    return None

def create_radar_chart(category_data):
    """Create a radar chart"""
    # Normalize data for radar chart
    normalized_data = category_data.copy()
    normalized_data['normalized_value'] = (normalized_data['value'] - normalized_data['value'].min()) / (normalized_data['value'].max() - normalized_data['value'].min())
    normalized_data['normalized_growth'] = (normalized_data['growth'] - normalized_data['growth'].min()) / (normalized_data['growth'].max() - normalized_data['growth'].min())

    categories = normalized_data['category'].tolist()
    values = normalized_data['normalized_value'].tolist()
    growth = normalized_data['normalized_growth'].tolist()

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values + [values[0]],  # Close the polygon
        theta=categories + [categories[0]],
        fill='toself',
        name='Value',
        line_color='rgba(102, 126, 234, 1)'
    ))

    fig.add_trace(go.Scatterpolar(
        r=growth + [growth[0]],  # Close the polygon
        theta=categories + [categories[0]],
        fill='toself',
        name='Growth',
        line_color='rgba(255, 99, 132, 1)'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )),
        showlegend=True,
        title="Performance Radar Chart",
        height=500
    )

    return fig

def create_treemap(category_data):
    """Create a treemap visualization"""
    fig = px.treemap(
        category_data,
        path=['category'],
        values='value',
        color='growth',
        color_continuous_scale='RdYlGn',
        title="Category Treemap"
    )

    fig.update_layout(height=500)
    return fig

def create_parallel_coordinates(data):
    """Create parallel coordinates plot"""
    numeric_data = data.select_dtypes(include=[np.number])

    if len(numeric_data.columns) >= 3:
        # Normalize data for better visualization
        normalized_data = (numeric_data - numeric_data.min()) / (numeric_data.max() - numeric_data.min())

        dimensions = []
        for col in normalized_data.columns:
            dimensions.append(dict(
                range=[0, 1],
                label=col,
                values=normalized_data[col]
            ))

        fig = go.Figure(data=go.Parcoords(
            line=dict(color=normalized_data.iloc[:, 0],
                     colorscale='Viridis',
                     showscale=True),
            dimensions=dimensions
        ))

        fig.update_layout(
            title="Parallel Coordinates Plot",
            height=500
        )

        return fig

    st.info("Need at least 3 numeric columns for parallel coordinates plot")
    return None