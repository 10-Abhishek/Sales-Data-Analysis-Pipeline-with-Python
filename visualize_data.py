import matplotlib.pyplot as plt


def plot_monthly(monthly):

    plt.figure()
    monthly.plot(kind="line")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.show()


def plot_products(product):

    plt.figure()
    product.head(10).plot(kind="bar")
    plt.title("Top Sub-Categories")
    plt.xlabel("Sub-Category")
    plt.ylabel("Sales")
    plt.show()


def plot_category(category):

    plt.figure()
    category.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category Distribution")
    plt.ylabel("")
    plt.show()


def plot_region(region):

    plt.figure()
    region.plot(kind="bar")
    plt.title("Region-wise Sales")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.show()