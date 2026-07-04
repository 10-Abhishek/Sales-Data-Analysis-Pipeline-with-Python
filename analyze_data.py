import pandas as pd

def load_cleaned_data():
    df = pd.read_csv("outputs/cleaned_data.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df


def compute_kpis(df):

    return {
        "total_sales": df["Sales"].sum(),
        "total_profit": df["Profit"].sum(),
        "total_orders": len(df)
    }


def product_analysis(df):
    return df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)


def category_analysis(df):
    return df.groupby("Category")["Sales"].sum().sort_values(ascending=False)


def region_analysis(df):
    return df.groupby("Region")["Sales"].sum().sort_values(ascending=False)


def monthly_trend(df):
    df["Month"] = df["Order Date"].dt.month
    return df.groupby("Month")["Sales"].sum()


def save_reports(kpis, product, category, region, monthly):

    with open("outputs/reports.csv", "w") as f:
        f.write("KPI,Value\n")
        for k, v in kpis.items():
            f.write(f"{k},{v}\n")

    product.to_csv("outputs/top_products.csv")
    category.to_csv("outputs/category_sales.csv")
    region.to_csv("outputs/region_sales.csv")
    monthly.to_csv("outputs/monthly_sales.csv")