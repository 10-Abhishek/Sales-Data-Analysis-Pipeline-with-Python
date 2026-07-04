from clean_data import load_data, clean_data, save_cleaned_data
from analyze_data import (
    load_cleaned_data,
    compute_kpis,
    product_analysis,
    category_analysis,
    region_analysis,
    monthly_trend,
    save_reports
)
from visualize_data import (
    plot_monthly,
    plot_products,
    plot_category,
    plot_region
)


def main():

    # 1. CLEAN
    df = load_data()
    df = clean_data(df)
    save_cleaned_data(df)

    # 2. ANALYZE
    df = load_cleaned_data()

    kpis = compute_kpis(df)
    product = product_analysis(df)
    category = category_analysis(df)
    region = region_analysis(df)
    monthly = monthly_trend(df)

    save_reports(kpis, product, category, region, monthly)

    # 3. VISUALIZE
    plot_monthly(monthly)
    plot_products(product)
    plot_category(category)
    plot_region(region)


if __name__ == "__main__":
    main()