#create a list name using today date 
t_day = "date of today"
#list of sold products
sold_products = []
list =(f"sold {t_day}")
#list of number of products
number = int(input("how many products"))
#price
for i in number:
    price = float(input("enter your price"))
    sold_products.append(price)
#calculation
total = sum(sold_products) 
print("total")   