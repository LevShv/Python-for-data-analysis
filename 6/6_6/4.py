import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Liberation Sans"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_parquet("6/data.parquet").copy()
df["revenue_k"] = df["revenue"] / 1000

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


def plot_conversion_by_channel():
    g = sns.displot(
        data=df,
        x="conversion",
        col="channel",
        col_order=channel_order,
        col_wrap=2,
        hue="channel",
        hue_order=channel_order,
        palette=channel_palette,
        kind="hist",
        kde=True,
        bins=10,
        legend=False,
        height=3.4,
        aspect=1.35,
        facet_kws={"sharex": True, "sharey": True},
    )
    g.set_titles("Канал: {col_name}")
    g.set_axis_labels("Конверсия, %", "Количество дней, шт.")
    g.set(ylim=(0, None))
    g.figure.suptitle("Распределение конверсии по каналам", y=1.02, fontsize=13, fontweight="bold")
    sns.despine(fig=g.figure)
    plt.show()


def plot_revenue_boxplot():
    fig, ax = plt.subplots(figsize=(10, 4.8), layout="constrained")
    sns.boxplot(
        data=df,
        x="region",
        order=region_order,
        y="revenue_k",
        hue="channel",
        hue_order=channel_order,
        palette=channel_palette,
        width=0.72,
        linewidth=1.1,
        ax=ax,
    )
    ax.set_title("Распределение выручки по регионам и каналам", loc="left", fontsize=13, fontweight="bold")
    ax.set_xlabel("Регион")
    ax.set_ylabel("Выручка, тыс. ₽")
    ax.set_ylim(bottom=0)
    ax.legend(title="Канал", frameon=True, loc="upper right")
    sns.despine(ax=ax)
    plt.show()


def plot_conversion_violin():
    fig, ax = plt.subplots(figsize=(8.5, 4.5), layout="constrained")
    sns.violinplot(
        data=df,
        x="region",
        order=region_order,
        y="conversion",
        hue="region",
        hue_order=region_order,
        palette=region_palette,
        inner="quartile",
        cut=0,
        legend=False,
        ax=ax,
    )
    ax.set_title("Распределение конверсии по регионам", loc="left", fontsize=13, fontweight="bold")
    ax.set_xlabel("Регион")
    ax.set_ylabel("Конверсия, %")
    ax.set_ylim(bottom=0)
    sns.despine(ax=ax)
    plt.show()


plot_conversion_by_channel()
plot_revenue_boxplot()
plot_conversion_violin()
