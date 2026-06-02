#打印测试
# print("Hello python")
# message = "Hello,world!"
# print(message)

# price = 3.14
# print(type(price))

# mixed_list = [1,'BTC',True,"SMA"]

# print(type(mixed_list))

# strategy_para = ('SMA',20,2.5)
# print(type(strategy_para))

# exchange_config ={
#     'name':'Binance',
#     'base_cur':'USDT',
#     'api_key':'your_api_key'
# }
# print(type(exchange_config))
# print(exchange_config['name'])

# price = 5000

# bitcoins_prices = [4800,5000,5200]

# for price in bitcoins_prices:
#     if price > 5000:
#         print("价格高于阈值，考虑可以卖出。")
#     else:
#         print("价格低于阈值，可以考虑买入")

# bitcoins_price = 5200
# target_price = 5000

# while bitcoins_price > target_price:
#     print("当前比特币价格高于目标价格，等待价格下跌")
#     print(bitcoins_price)
#     bitcoins_price -= 1000
#     print(bitcoins_price)

# print("当前比特币价格低于目标价格，可以买入")

# def greet(name):
#     print("Hello," + name + "!")

# greet("Alice")

# def calucte_position_val(price,quantity):
#     position_value = price*quantity
#     return position_value

# stock_price = 50
# stock_quantity = 100
# position_val = calucte_position_val(stock_price,stock_quantity)

# print(position_val)

import numpy as np

data = [1.5,2.7,3.1,4.2,5.6]

mean = np.mean(data)
print("Mean:",mean)

print("Test")
 