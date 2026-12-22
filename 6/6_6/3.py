import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

plt.style.use("seaborn-v0_8-whitegrid")

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Liberation Sans"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_parquet("6/data.parquet").sort_values("date").reset_index(drop=True)
rev_k = df["revenue"] / 1000

# Цвета из палитры Okabe–Ito (без красно-зелёной пары)
color_rev = "#0072B2"
color_users = "#E69F00"

fig, ax1 = plt.subplots(figsize=(11, 5), layout="constrained")

# 3.1 Левая ось Y — выручка
line_rev = ax1.plot(
    df["date"], rev_k, color=color_rev, linewidth=2.0, label="Выручка, тыс. ₽"
)[0]
ax1.set_title("Динамика выручки и числа пользователей по дням", loc="left", fontsize=13, fontweight="bold")
ax1.set_xlabel("Дата (день)")
ax1.set_ylabel("Выручка, тыс. ₽", color=color_rev)
ax1.tick_params(axis="y", labelcolor=color_rev)
ax1.set_ylim(0, rev_k.max() * 1.18)  # старт от 0 + запас сверху под аннотацию
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))

# Правая ось Y — пользователи (отключаем вторую сетку, чтобы не было визуальной каши)
ax2 = ax1.twinx()
line_users = ax2.plot(
    df["date"], df["users"], color=color_users, linewidth=1.6, linestyle="--", alpha=0.85,
    label="Пользователи, чел."
)[0]
ax2.set_ylabel("Пользователи, чел.", color=color_users)
ax2.tick_params(axis="y", labelcolor=color_users)
ax2.set_ylim(0, df["users"].max() * 1.18)
ax2.grid(False)

ax1.spines["top"].set_visible(False)
ax2.spines["top"].set_visible(False)

# Общая легенда для обеих осей
ax1.legend(
    [line_rev, line_users],
    [line_rev.get_label(), line_users.get_label()],
    loc="upper left",
    frameon=True,
)

# 3.2 Аннотация с максимальным значением выручки
max_idx = rev_k.idxmax()
max_date = df.loc[max_idx, "date"]
max_val = rev_k.loc[max_idx]

ax1.scatter([max_date], [max_val], color=color_rev, s=55, zorder=5)
ax1.annotate(
    f"Максимум: {max_val:.1f} тыс. ₽\n({max_date:%d.%m.%Y})",
    xy=(max_date, max_val),
    xytext=(-130, -32),
    textcoords="offset points",
    fontsize=9.5,
    bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor=color_rev, alpha=0.95),
    arrowprops=dict(arrowstyle="->", color=color_rev, lw=1.4, connectionstyle="arc3,rad=0.15"),
)

# 3.3 Сохранение в PNG и SVG с dpi=150
fig.savefig("6/revenue_users.png", dpi=150)
fig.savefig("6/revenue_users.svg", dpi=150)
plt.show()
