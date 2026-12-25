"""A1: clean the raw daily sales and save data/clean_daily_sales.csv."""
import pandas as pd

RAW_PATH = "data/raw_daily_sales.csv"
CLEAN_PATH = "data/clean_daily_sales.csv"
MAX_DAILY_UNITS = 1000


def report(rule, before, after):
    """Print rows, distinct sku_id and blank units_sold before and after a rule."""
    print(rule)
    print(f"  rows              : {len(before)} -> {len(after)}")
    print(f"  distinct sku_id   : {before['sku_id'].nunique()} -> {after['sku_id'].nunique()}")
    print(f"  blank units_sold  : {before['units_sold'].isna().sum()} -> {after['units_sold'].isna().sum()}")


def drop_duplicate_rows(df):
    """Rule 1: drop rows that are exact copies of another row."""
    return df.drop_duplicates()


def fix_sku_id(df):
    """Rule 2: strip spaces from sku_id and make it uppercase."""
    return df.assign(sku_id=df["sku_id"].str.strip().str.upper())


def fix_price(df):
    """Rule 3: turn selling_price text into a whole number column price_inr."""
    digits = df["selling_price"].astype(str).str.replace(r"[^0-9]", "", regex=True)
    return df.assign(price_inr=digits.astype(int)).drop(columns="selling_price")


def blank_entry_errors(df):
    """Rule 4: set units_sold above 1,000 to blank, because it is an entry error."""
    return df.assign(units_sold=df["units_sold"].mask(df["units_sold"] > MAX_DAILY_UNITS))


def keep_blanks(df):
    """Rule 5: leave every other blank units_sold blank; it is not 0."""
    return df


def main():
    """Apply the five rules in order, report each one and save the clean file."""
    rules = [
        ("Rule 1: drop exact duplicate rows", drop_duplicate_rows),
        ("Rule 2: strip spaces and uppercase sku_id", fix_sku_id),
        ("Rule 3: selling_price text to price_inr", fix_price),
        ("Rule 4: blank units_sold above 1,000", blank_entry_errors),
        ("Rule 5: keep other blanks as blank", keep_blanks),
    ]
    df = pd.read_csv(RAW_PATH)
    for name, rule in rules:
        cleaned = rule(df)
        report(name, df, cleaned)
        df = cleaned

    df = df[["sale_date", "sku_id", "units_sold", "price_inr"]]
    df.to_csv(CLEAN_PATH, index=False)
    print(f"Saved {CLEAN_PATH} with {len(df)} rows")


if __name__ == "__main__":
    main()