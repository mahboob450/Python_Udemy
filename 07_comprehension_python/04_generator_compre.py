daily_sales=[5,10,12,7,3,8,9,15]
total_cups=sum(sale for sale in daily_sales  if sale>5)

print(total_cups) #<generator object <genexpr> at 0x000001D9D18AB5E0> need to be consumed 