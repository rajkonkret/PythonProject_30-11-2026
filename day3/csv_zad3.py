import pandas

# pip install pandas

data = pandas.read_csv("records_discount.csv")

print(data)
#    sku  exp_date  price
# 0    1     today    100
# 1    2     today    100
# 2    3  tomorrow    100
# 3    4     today    100
# 4    5  tomorrow    100
# 5    6     today    100

print(data.columns)
# Index(['sku', 'exp_date', 'price'], dtype='str')
