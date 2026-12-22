import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_parquet("6/data.parquet")

def clean_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#888888")
    ax.spines["bottom"].set_color("#888888")
    ax.tick_params(colors="#444444")

def plot_revenue(ax, color="#0072B2", date_interval=None):
    ax.plot(df["date"], df["revenue"] / 1000, color=color, linewidth=1.8)
    ax.set_title("Динамика дневной выручки", loc="left", fontsize=12, fontweight="bold")
    ax.set_xlabel("Дата (день)")
    ax.set_ylabel("Выручка, тыс. ₽")
    ax.set_ylim(bottom=0)
    if date_interval:
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=date_interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    clean_axes(ax)


def plot_conversion(ax, color="#0072B2"):
    ax.hist(df["conversion"], bins=12, color=color, edgecolor="white", linewidth=0.8)
    ax.set_title("Распределение конверсии", loc="left", fontsize=12, fontweight="bold")
    ax.set_xlabel("Конверсия, %")
    ax.set_ylabel("Количество дней, шт.")
    ax.set_ylim(bottom=0)
    clean_axes(ax)


def plot_scatter(ax, color="#0072B2"):
    ax.scatter(
        df["users"], df["revenue"] / 1000, color=color, alpha=0.75, s=36, edgecolors="none"
    )
    ax.set_title("Пользователи и выручка", loc="left", fontsize=12, fontweight="bold")
    ax.set_xlabel("Пользователи, чел.")
    ax.set_ylabel("Выручка, тыс. ₽")
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=0)
    clean_axes(ax)


def show_single(plot_fn, figsize=(8, 4)):
    fig, ax = plt.subplots(figsize=figsize, layout="constrained")
    plot_fn(ax)
    plt.show()


def show_all():
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.3), layout="constrained")
    plot_revenue(axes[0], color="#0072B2", date_interval=25)
    plot_conversion(axes[1], color="#56B4E9")
    plot_scatter(axes[2], color="#E69F00")

    print("Число Axes на Figure:", len(fig.axes))
    print("Line Artists на axes[0]:", len(axes[0].lines))
    print("Patch Artists (столбцы) на axes[1]:", len(axes[1].patches))
    print("Collection Artists (точки) на axes[2]:", len(axes[2].collections))
    plt.show()


show_single(plot_revenue, figsize=(9, 4))
show_single(plot_conversion, figsize=(7, 4))
show_single(plot_scatter, figsize=(7, 4.5))
show_all()
