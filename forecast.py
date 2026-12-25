"""B1, B2 and E3: festive-uplift forecast for the next four weeks."""
import os

import numpy as np
import pandas as pd

WEEKLY_PATH = "data/weekly_demand.csv"
CALENDAR_PATH = "data/calendar.csv"
SKU_PATH = "data/sku_master.csv"
FORECAST_PATH = "outputs/forecast_next4w.csv"
COLD_START_PATH = "outputs/forecast_cold_start.csv"

ORIGIN = 144
HORIZON = 4
WINDOW = 12
MIN_WEEKS = 4


def load_weekly():
    """Return the weekly demand table with each SKU's category added."""
    weekly = pd.read_csv(WEEKLY_PATH)
    sku = pd.read_csv(SKU_PATH)
    return weekly.merge(sku[["sku_id", "category"]], on="sku_id")


def load_week_labels():
    """Return one row per calendar week: week_no, week_start, festival_label."""
    calendar = pd.read_csv(CALENDAR_PATH)
    return calendar[["week_no", "week_start", "festival_label"]].drop_duplicates()


def window_stats(weekly, week):
    """Return n_weeks, mean and sample SD of non-festive weeks in week-12 to week-1, per SKU."""
    in_window = weekly["week_no"].between(week - WINDOW, week - 1)
    history = weekly[in_window & (weekly["is_festive_week"] == 0)]
    stats = history.groupby("sku_id")["weekly_units"].agg(["count", "mean", "std"])
    return stats.rename(columns={"count": "n_weeks", "mean": "baseline_units", "std": "sd"})


def baseline(weekly, week):
    """R2: return the baseline for `week` of every qualifying SKU (4 or more non-festive weeks)."""
    stats = window_stats(weekly, week)
    return stats.loc[stats["n_weeks"] >= MIN_WEEKS, "baseline_units"]


def festive_multipliers(origin):
    """R4: return the mean R3 ratio per (category, festival_label), using weeks up to origin only."""
    weekly = load_weekly()
    weekly = weekly[weekly["week_no"] <= origin]
    festive = weekly[weekly["is_festive_week"] == 1]
    ratios = []
    for week, rows in festive.groupby("week_no"):
        base = baseline(weekly, week)
        rows = rows[rows["sku_id"].isin(base.index)]
        ratios.append(rows.assign(ratio=rows["weekly_units"] / rows["sku_id"].map(base)))
    return pd.concat(ratios).groupby(["category", "festival_label"])["ratio"].mean()


def add_forecast(base, origin):
    """R5: cross SKUs with the next four weeks and apply multiplier and price."""
    labels = load_week_labels()
    weeks = labels[labels["week_no"].between(origin + 1, origin + HORIZON)]
    multipliers = festive_multipliers(origin).rename("multiplier").reset_index()
    out = base.merge(weeks, how="cross")
    out = out.merge(multipliers, on=["category", "festival_label"], how="left")
    missing = out["festival_label"].notna() & out["multiplier"].isna()
    if missing.any():
        raise ValueError("A festival week has no multiplier in the history")
    out["multiplier"] = out["multiplier"].fillna(1.0)
    out["forecast_units"] = out["baseline_units"] * out["multiplier"]
    out["value_inr"] = out["forecast_units"] * out["price_inr"]
    return out.sort_values(["sku_id", "week_no"], ignore_index=True)


def sku_details(weekly):
    """Return the category and the fixed price of each SKU."""
    return weekly[["sku_id", "category", "price_inr"]].drop_duplicates()


def make_forecast(origin):
    """R5: forecast weeks origin+1 to origin+4 for every qualifying SKU, using weeks up to origin."""
    weekly = load_weekly()
    weekly = weekly[weekly["week_no"] <= origin]
    base = baseline(weekly, origin + 1).reset_index()
    out = add_forecast(base.merge(sku_details(weekly), on="sku_id"), origin)
    return out[["sku_id", "week_no", "week_start", "festival_label", "baseline_units",
                "multiplier", "forecast_units", "price_inr", "value_inr"]]


def cold_start_stats(weekly, origin):
    """Return baseline, SD and week count of the SKUs that fail the 4-week rule."""
    stats = window_stats(weekly[weekly["week_no"] <= origin], origin + 1)
    cold = stats[stats["n_weeks"] < MIN_WEEKS].reset_index()
    return cold.merge(sku_details(weekly), on="sku_id")


def make_cold_start_forecast(origin):
    """E3 (b): forecast the cold-start SKUs from their own few non-festive weeks."""
    out = add_forecast(cold_start_stats(load_weekly(), origin), origin)
    return out[["sku_id", "week_no", "festival_label", "n_weeks", "baseline_units",
                "multiplier", "forecast_units", "price_inr", "value_inr"]]


def navratri_check(origin):
    """E3 (c): compare predicted and actual units of the cold-start SKUs in Navratri weeks."""
    weekly = load_weekly()
    cold = cold_start_stats(weekly, origin)[["sku_id", "baseline_units"]]
    recent = weekly["week_no"].between(origin - WINDOW + 1, origin)
    rows = weekly[recent & (weekly["festival_label"] == "Navratri")].merge(cold, on="sku_id")
    multipliers = festive_multipliers(origin).rename("multiplier").reset_index()
    rows = rows.merge(multipliers, on=["category", "festival_label"])
    rows["predicted"] = rows["baseline_units"] * rows["multiplier"]
    rows["ape"] = (rows["weekly_units"] - rows["predicted"]).abs() / rows["weekly_units"] * 100
    return rows[["sku_id", "week_no", "baseline_units", "multiplier", "predicted",
                 "weekly_units", "ape"]].sort_values(["sku_id", "week_no"])


def cold_start_intervals(origin):
    """E3 (d): return baseline +/- 1.96 x SD / sqrt(n) for each cold-start SKU."""
    cold = cold_start_stats(load_weekly(), origin)
    half_width = 1.96 * cold["sd"] / np.sqrt(cold["n_weeks"])
    cold["lower"] = cold["baseline_units"] - half_width
    cold["upper"] = cold["baseline_units"] + half_width
    return cold[["sku_id", "n_weeks", "baseline_units", "sd", "lower", "upper"]]


def main():
    """Save both forecasts and print the B2 and E3 results."""
    os.makedirs("outputs", exist_ok=True)
    forecast = make_forecast(ORIGIN)
    forecast.to_csv(FORECAST_PATH, index=False)
    print(f"B2: saved {FORECAST_PATH} with {len(forecast)} rows")
    print("B2: cluster total per forecast week")
    weekly_total = forecast.groupby(["week_no", "festival_label"], dropna=False)[
        ["forecast_units", "value_inr"]].sum().round(0).astype(int)
    print(weekly_total.reset_index().to_string(index=False))
    print(f"B2: 4-week total: {forecast['forecast_units'].sum():.0f} units, "
          f"INR {forecast['value_inr'].sum():.0f}")

    cold = make_cold_start_forecast(ORIGIN)
    cold.to_csv(COLD_START_PATH, index=False)
    print(f"B2: cold-start SKUs left out: {', '.join(cold['sku_id'].unique())}")
    print(f"E3 (b): saved {COLD_START_PATH} with {len(cold)} rows")
    print(cold.round(2).to_string(index=False))
    print(f"E3 (b): cold-start total: {cold['forecast_units'].sum():.0f} units, "
          f"INR {cold['value_inr'].sum():.0f}")
    print("E3 (c): Navratri reality check")
    check = navratri_check(ORIGIN)
    print(check.round(2).to_string(index=False))
    print(f"E3 (c): mean ape {check['ape'].mean():.2f}%")
    print("E3 (d): baseline intervals")
    print(cold_start_intervals(ORIGIN).round(2).to_string(index=False))


if __name__ == "__main__":
    main()