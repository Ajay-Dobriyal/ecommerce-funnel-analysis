from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(31)
    n = 5000
    device = rng.choice(["Mobile", "Desktop", "Tablet"], n, p=[.62, .32, .06])
    source = rng.choice(["Organic", "Paid", "Email", "Referral"], n)
    view_p = np.where(device == "Desktop", .78, .68)
    view = rng.random(n) < view_p
    cart = view & (rng.random(n) < np.where(source == "Email", .34, .25))
    checkout = cart & (rng.random(n) < np.where(device == "Desktop", .72, .62))
    purchase = checkout & (rng.random(n) < np.where(device == "Desktop", .68, .54))
    df = pd.DataFrame({"device": device, "source": source, "sessions": 1, "product_view": view, "add_to_cart": cart, "checkout": checkout, "purchase": purchase})
    stages = ["sessions", "product_view", "add_to_cart", "checkout", "purchase"]
    funnel = pd.DataFrame({"stage": stages, "sessions": [len(df), *(int(df[s].sum()) for s in stages[1:])]})
    funnel["conversion_from_previous"] = funnel.sessions / funnel.sessions.shift(1)
    funnel.loc[0, "conversion_from_previous"] = 1.0
    by_device = df.groupby("device", as_index=False).agg(sessions=("sessions", "sum"), views=("product_view", "sum"), carts=("add_to_cart", "sum"), checkouts=("checkout", "sum"), purchases=("purchase", "sum"))
    by_device["purchase_rate"] = by_device.purchases / by_device.sessions
    OUT.mkdir(exist_ok=True)
    funnel.to_csv(OUT / "overall_funnel.csv", index=False)
    by_device.to_csv(OUT / "funnel_by_device.csv", index=False)
    ax = funnel.plot.bar(x="stage", y="sessions", legend=False, title="Sessions reaching each stage (synthetic)", color="#f28e2b")
    ax.tick_params(axis="x", rotation=25)
    ax.set_ylabel("Sessions")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "funnel.png", dpi=150)
    plt.close(ax.figure)
    print(funnel.to_string(index=False))
    print("\nPurchase rate by device:\n", by_device[["device", "sessions", "purchase_rate"]].to_string(index=False))


if __name__ == "__main__":
    main()
