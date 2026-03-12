# ===============================
# Assignment 11 - Matplotlib
# Core Plot Types & Visualization
# ===============================

import matplotlib.pyplot as plt


# ======================================
# Sample Sales Dataset
# ======================================

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [1200, 1500, 1800, 1700, 2000, 2200]


# ======================================
# Task 1 : Line Plot (Sales Trend)
# ======================================

plt.figure()

plt.plot(months, sales)

plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.show()



# ======================================
# Task 2 : Scatter Plot
# ======================================

advertising = [200, 300, 400, 350, 500, 600]
sales_scatter = [1200, 1500, 1800, 1700, 2000, 2200]

plt.figure()

plt.scatter(advertising, sales_scatter)

plt.title("Advertising Spend vs Sales")
plt.xlabel("Advertising Budget")
plt.ylabel("Sales")

plt.show()



# ======================================
# Task 3 : Bar Plot (Vertical & Horizontal)
# ======================================

products = ["Laptop", "Mobile", "Tablet", "Headphones"]
product_sales = [250, 400, 150, 200]

# Vertical Bar Chart
plt.figure()

plt.bar(products, product_sales)

plt.title("Product Sales (Vertical Bar)")
plt.xlabel("Products")
plt.ylabel("Units Sold")

plt.show()


# Horizontal Bar Chart
plt.figure()

plt.barh(products, product_sales)

plt.title("Product Sales (Horizontal Bar)")
plt.xlabel("Units Sold")
plt.ylabel("Products")

plt.show()



# ======================================
# Task 4 : Multiple Bar Plot
# ======================================

years = ["2022", "2023", "2024"]

electronics_sales = [500, 650, 700]
clothing_sales = [400, 550, 600]

x = range(len(years))
width = 0.4

plt.figure()

plt.bar(x, electronics_sales, width=width, label="Electronics")
plt.bar([i + width for i in x], clothing_sales, width=width, label="Clothing")

plt.title("Sales Comparison by Year")
plt.xlabel("Years")
plt.ylabel("Sales")

plt.xticks([i + width/2 for i in x], years)

plt.legend()

plt.show()



# ======================================
# Task 5 : Stacked Bar Chart
# ======================================

men_sales = [200, 300, 350]
women_sales = [250, 320, 400]

plt.figure()

plt.bar(years, men_sales, label="Men")
plt.bar(years, women_sales, bottom=men_sales, label="Women")

plt.title("Stacked Sales by Category")
plt.xlabel("Year")
plt.ylabel("Sales")

plt.legend()

plt.show()



# ======================================
# Task 6 : Histogram (Marks Distribution)
# ======================================

marks = [78, 85, 90, 66, 72, 88, 95, 70, 68, 80, 76, 92, 84]

plt.figure()

plt.hist(marks, bins=5)

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.show()



# ======================================
# Task 7 : Pie Chart (Market Share)
# ======================================

companies = ["Apple", "Samsung", "Xiaomi", "Others"]
market_share = [35, 30, 20, 15]

plt.figure()

plt.pie(market_share, labels=companies, autopct='%1.1f%%')

plt.title("Smartphone Market Share")

plt.show()