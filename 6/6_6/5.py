import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_parquet("6/data.parquet").sort_values("date").copy()
df["revenue_k"] = (df["revenue"] / 1000).round(2)
df["week"] = df["date"].dt.to_period("W").dt.start_time.dt.strftime("%Y-%m-%d")

channel_order = ["organic", "ads", "email", "social"]
region_order = ["North", "South", "East", "West"]

channel_palette = {
    "organic": "#0072B2",
    "ads": "#E69F00",
    "email": "#56B4E9",
    "social": "#CC79A7",
}
region_palette = {
    "North": "#0072B2",
    "South": "#E69F00",
    "East": "#56B4E9",
    "West": "#CC79A7",
}


def plot_channels_line():
    fig = go.Figure()
    for ch in channel_order:
        sub = df[df["channel"] == ch]
        fig.add_trace(
            go.Scatter(
                x=sub["date"],
                y=sub["revenue_k"],
                mode="lines+markers",
                name=ch,
                line=dict(color=channel_palette[ch], width=2),
                marker=dict(size=5),
                customdata=sub[["users", "conversion", "region"]],
                hovertemplate=(
                    "Канал: " + ch
                    + "<br>Дата: %{x|%d.%m.%Y}"
                    + "<br>Выручка: %{y:.1f} тыс. ₽"
                    + "<br>Пользователи: %{customdata[0]} чел."
                    + "<br>Конверсия: %{customdata[1]:.2f}%"
                    + "<br>Регион: %{customdata[2]}"
                    + "<extra></extra>"
                ),
            )
        )
    fig.update_layout(
        title="Динамика выручки по каналам",
        template="plotly_white",
        xaxis_title="Дата (день)",
        yaxis_title="Выручка, тыс. ₽",
        yaxis_rangemode="tozero",
        legend_title="Канал",
        hovermode="closest",
    )
    fig.show()
    return fig


def plot_users_region_scatter():
    fig = px.scatter(
        df,
        x="conversion",
        y="revenue_k",
        size="users",
        color="region",
        category_orders={"region": region_order},
        color_discrete_map=region_palette,
        hover_data={
            "date": "|%d.%m.%Y",
            "channel": True,
            "region": True,
            "users": True,
            "conversion": ":.2f",
            "revenue_k": ":.1f",
        },
        labels={
            "conversion": "Конверсия, %",
            "revenue_k": "Выручка, тыс. ₽",
            "users": "Пользователи, чел.",
            "region": "Регион",
            "channel": "Канал",
            "date": "Дата",
        },
        title="Выручка и конверсия по регионам",
        template="plotly_white",
        size_max=32,
    )
    fig.update_xaxes(rangemode="tozero")
    fig.update_yaxes(rangemode="tozero")
    fig.show()
    return fig


def plot_weekly_animated_scatter():
    max_conv = df["conversion"].max() * 1.1
    max_rev = df["revenue_k"].max() * 1.1
    weeks = sorted(df["week"].unique())
    fig = px.scatter(
        df,
        x="conversion",
        y="revenue_k",
        size="users",
        color="region",
        animation_frame="week",
        category_orders={"region": region_order, "week": weeks},
        color_discrete_map=region_palette,
        range_x=[0, max_conv],
        range_y=[0, max_rev],
        hover_data={
            "date": "|%d.%m.%Y",
            "channel": True,
            "users": True,
            "conversion": ":.2f",
            "revenue_k": ":.1f",
        },
        labels={
            "conversion": "Конверсия, %",
            "revenue_k": "Выручка, тыс. ₽",
            "users": "Пользователи, чел.",
            "region": "Регион",
            "channel": "Канал",
            "date": "Дата",
            "week": "Неделя",
        },
        title="Динамика выручки и конверсии по неделям",
        template="plotly_white",
        size_max=32,
    )
    fig.show()
    return fig


def save_standalone_html(fig, path="6/channels_line.html"):
    fig.write_html(path, include_plotlyjs=True, full_html=True)

fig_line = plot_channels_line()
plot_users_region_scatter()
plot_weekly_animated_scatter()
save_standalone_html(fig_line)
