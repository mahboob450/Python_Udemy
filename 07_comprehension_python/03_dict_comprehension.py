tea_prices_inr={
    "masala chai":40,
    "green chai":100,
    "lemon chai":400,
     
}


tea_price_usd={tea:price/80 for tea,price in tea_prices_inr.items()}

print(tea_price_usd)