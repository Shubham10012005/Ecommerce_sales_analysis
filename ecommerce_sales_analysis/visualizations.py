import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ------------------ Load & Prepare Data ------------------
df = pd.read_csv("data/sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Price"] * df["Quantity"]
df["Month"] = df["Date"].dt.month

# ------------------ DARK UI THEME ------------------
plt.rcParams.update({
    "figure.figsize": (14, 5),
    "figure.facecolor": "#0E1117",
    "axes.facecolor": "#161B22",
    "axes.edgecolor": "#30363D",
    "axes.labelcolor": "#E6EDF3",
    "text.color": "#E6EDF3",
    "xtick.color": "#C9D1D9",
    "ytick.color": "#C9D1D9",
    "axes.titlesize": 16,
    "axes.labelsize": 12,
    "font.size": 11,
    "axes.grid": True,
    "grid.color": "#30363D",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6
})

def clean_spines(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#30363D")
    ax.spines["bottom"].set_color("#30363D")

# ------------------ Prepare Data ------------------
monthly_sales = df.groupby("Month")["Revenue"].sum()
top_products = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values()
)

# ------------------ Create Dashboard ------------------
fig, (ax1, ax2) = plt.subplots(1, 2)

# -------- Monthly Revenue (Multi-Color Bars) --------
colors_month = plt.cm.viridis(
    np.linspace(0.3, 0.9, len(monthly_sales))
)

bars1 = ax1.bar(
    monthly_sales.index,
    monthly_sales.values,
    width=0.55,
    color=colors_month
)

ax1.set_title("Monthly Revenue Overview", loc="left", pad=15)
ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue (₹)")
ax1.set_xticks(monthly_sales.index)
ax1.grid(axis="x", visible=False)

for bar in bars1:
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() * 1.01,
        f"₹{int(bar.get_height()):,}",
        ha="center",
        va="bottom",
        fontsize=10
    )

clean_spines(ax1)

# -------- Top Products (Multi-Color Horizontal Bars) --------
colors_prod = plt.cm.viridis(
    np.linspace(0.3, 0.9, len(top_products))
)

bars2 = ax2.barh(
    top_products.index,
    top_products.values,
    height=0.55,
    color=colors_prod
)

ax2.set_title("Top Selling Products", loc="left", pad=15)
ax2.set_xlabel("Units Sold")
ax2.grid(axis="y", visible=False)

for bar in bars2:
    ax2.text(
        bar.get_width() * 1.01,
        bar.get_y() + bar.get_height() / 2,
        f"{int(bar.get_width())}",
        va="center",
        ha="left",
        fontsize=10
    )

clean_spines(ax2)

plt.tight_layout()
plt.show()
