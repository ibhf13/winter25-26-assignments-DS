import numpy as np
import pandas as pd

# ensure correct display of floating-point numbers
np.set_printoptions(suppress=True)

# Part 1
product_ids = np.arange(1001, 1021, 2)
current_stock = np.random.randint(1, 50, size=10)
average_weekly_sales = np.round(np.random.uniform(1, 10, size=10), 1)
unit_cost = np.round(np.random.uniform(20, 500, size=10), 2)

print(f"product_ids: {product_ids}\t and it has ({len(product_ids)} items)")
print(f"current_stock: {current_stock}\t and it has ({len(current_stock)} items)")
print(
    f"average_weekly_sales: {average_weekly_sales}\t and it has ({len(average_weekly_sales)} items)"
)
print(f"unit_cost: {unit_cost}\t and it has ({len(unit_cost)} items) \n\n")


inventory_data = np.column_stack((current_stock, average_weekly_sales, unit_cost))
# static data for testing
# inventory_data = np.array(
#     [
#         [30, 7.2, 473.48],
#         [29, 2.0, 267.89],
#         [32, 1.2, 333.12],
#         [3, 6.2, 350.81],
#         [17, 8.2, 213.99],
#         [45, 2.3, 222.03],
#         [39, 5.3, 356.9],
#         [31, 2.2, 128.92],
#         [6, 2.6, 184.86],
#         [7, 1.8, 171.38],
#     ]
# )
print(inventory_data)
print(inventory_data.shape)
print(inventory_data.dtype)

total_value_using_1_dimensional_array = current_stock * unit_cost
total_value_using_2_dimensional_array = inventory_data[:, 0] * inventory_data[:, 2]
print(f"total value : {total_value_using_1_dimensional_array}")
print(f"total value : {total_value_using_2_dimensional_array}")
print("\n\n")
print(f"products 3 to 7 product wise: {inventory_data[2:7]}")
print(f"products 3 to 7 index wise: {inventory_data[3:8]}")
print("\n\n")

average_sales = np.mean(inventory_data[:, 1])
average_sales2 = round(average_weekly_sales.sum() / len(average_weekly_sales), 2)
print(
    f"average of average weekly sales : {round(average_sales, 2)} or {average_sales2}"
)
print("\n\n")
print(f"unit cost of first product : {inventory_data[0, 2]}")

print("\n\n ------------------------------------- \n\n")

# Part 2: Advanced NumPy Analysis (Re-stocking Logic)

weeks_of_stock = inventory_data[:, 0] / inventory_data[:, 1]
print(f"Weeks of stock: {np.round(weeks_of_stock, 2)}")

endangered_stocks = weeks_of_stock < 4
print(f"Endangered stocks: {endangered_stocks}")

endangered_stocks_info = inventory_data[endangered_stocks]
print(f"Endangered stocks info: \n{endangered_stocks_info}")


reorder_quantity = (4 * inventory_data[:, 1]) - inventory_data[:, 0]
print(f"Reorder quantity before adjustment: {reorder_quantity}")

############################################################################
#                   Question To Mentors!!                                  #
# whats faster and best practice for such cases loops or boolean indexing  #
#                                                                          #
############################################################################

# negative_stock = reorder_quantity < 0
# reorder_quantity[negative_stock] = 0

# for i in range(len(reorder_quantity)):
#     if reorder_quantity[i] < 0:
#         reorder_quantity[i] = 0

negative_stock = reorder_quantity < 0
reorder_quantity[negative_stock] = 0
print(f"Reorder quantity after adjustment: {reorder_quantity}")

reorder_quantity = reorder_quantity.reshape(10, 1)
print(f"Reorder quantity reshaped:\n{reorder_quantity}")

combined_data = np.concatenate([inventory_data, reorder_quantity], axis=1)
print(f"Combined data with reorder quantity:\n{np.round(combined_data, 2)}")

combined_data_with_ids = np.concatenate(
    [product_ids.reshape(10, 1), combined_data], axis=1
)
print(f"Combined data with product IDs:\n{np.round(combined_data_with_ids, 2)}")

print("\n\n ------------------------------------- \n\n")

# Part 3: Introduction to Pandas (Viewing the Results)

e_commerce_inventory_df = pd.DataFrame(
    combined_data_with_ids,
    columns=["Product ID", "Stocks", "Weekly Sales", "Cost", "Reorder Qty"],
)
# print the entire DataFrame without the number of rows being  printed
print(
    f"E-commerce Inventory DataFrame: \n\n{e_commerce_inventory_df.to_string(index=False)}",
)
print(
    f"\nOnly 'Stocks' and 'Reorder Qty' columns: \n{e_commerce_inventory_df[['Stocks', 'Reorder Qty']]}"
)
print(f"\nFirst 5 rows: \n{e_commerce_inventory_df.head()}")
