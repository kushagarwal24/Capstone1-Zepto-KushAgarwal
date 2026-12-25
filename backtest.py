"""C1 to C3: backtest the forecast at three origins and build the accuracy band."""
import pandas as pd

from forecast import FORECAST_PATH, load_weekly, make_forecast

BACKTEST_PATH = "outputs/backtest.csv"
ORIGINS = [94, 113, 134]


def ape(actual, forecast):
    """Absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100


def run_backtest():
    """C1: forecast from each origin and attach actuals, the no-uplift forecast and both errors."""
    weekly = load_weekly()
    actuals = weekly[["sku_id", "week_no", "category", "is_festive_week", "weekly_units"]]
    actuals = actuals.rename(columns={"weekly_units": "actual_units"})
    runs = [make_forecast(origin).assign(origin=origin) for origin in ORIGINS]
    out = pd.concat(runs, ignore_index=True).merge(actuals, on=["sku_id", "week_no"])
    out["no_uplift_units"] = out["baseline_units"]
    out["ape_model"] = ape(out["actual_units"], out["forecast_units"])
    out["ape_no_uplift"] = ape(out["actual_units"], out["no_uplift_units"])
    return out[["origin", "sku_id", "category", "week_no", "week_start", "festival_label",
                "is_festive_week", "baseline_units", "multiplier", "forecast_units",
                "no_uplift_units", "actual_units", "ape_model", "ape_no_uplift"]]


def print_mape(backtest):
    """C2: print the mean ape overall, by week type, by category and by origin."""
    errors = ["ape_model", "ape_no_uplift"]
    print("C2: MAPE overall (%)")
    print(backtest[errors].mean().round(2).to_string())
    for column in ["is_festive_week", "category", "origin"]:
        print(f"C2: MAPE by {column} (%)")
        table = backtest.groupby(column)[errors].mean().round(2)
        table["rows"] = backtest.groupby(column).size()
        print(table.to_string())


def accuracy_band(backtest):
    """C3: print the error statistics and return the lower and upper band factors."""
    error = (backtest["actual_units"] - backtest["forecast_units"]) / backtest["forecast_units"]
    mean, sd = error.mean(), error.std()
    lower, upper = 1 + mean - 1.96 * sd, 1 + mean + 1.96 * sd
    within_1 = ((error - mean).abs() <= sd).mean() * 100
    within_2 = ((error - mean).abs() <= 2 * sd).mean() * 100
    inside = backtest["actual_units"].between(
        backtest["forecast_units"] * lower, backtest["forecast_units"] * upper).mean() * 100
    print(f"C3: mu = {mean:.4f}, s = {sd:.4f}")
    print(f"C3: band = forecast x {lower:.4f} to forecast x {upper:.4f}")
    print(f"C3: within 1 s = {within_1:.1f}% (rule 68%), within 2 s = {within_2:.1f}% (rule 95%)")
    print(f"C3: backtest actuals inside the band = {inside:.1f}%")
    return lower, upper


def add_band(lower, upper):
    """C3: add lower_units and upper_units to the saved four-week forecast."""
    forecast = pd.read_csv(FORECAST_PATH)
    forecast["lower_units"] = forecast["forecast_units"] * lower
    forecast["upper_units"] = forecast["forecast_units"] * upper
    forecast.to_csv(FORECAST_PATH, index=False)
    value_low = (forecast["lower_units"] * forecast["price_inr"]).sum()
    value_high = (forecast["upper_units"] * forecast["price_inr"]).sum()
    print(f"C3: 4-week band = {forecast['lower_units'].sum():.0f} to "
          f"{forecast['upper_units'].sum():.0f} units, INR {value_low:.0f} to INR {value_high:.0f}")


def main():
    """Run C1 to C3 and save the outputs."""
    backtest = run_backtest()
    backtest.to_csv(BACKTEST_PATH, index=False)
    print(f"C1: saved {BACKTEST_PATH} with {len(backtest)} rows")
    print_mape(backtest)
    add_band(*accuracy_band(backtest))


if __name__ == "__main__":
    main()
