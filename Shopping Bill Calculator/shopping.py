import numpy as np

prices = np.array([19.99, 5.50, 12.00, 45.25])
quantities = np.array([2, 10, 4, 1])

product_totals = prices*quantities
print("product totals: ",product_totals)
print("total bill: ",np.sum(product_totals))

print("product total after 10%: ", product_totals - product_totals*0.1)
print("Most expensive product: ",np.max(product_totals))

