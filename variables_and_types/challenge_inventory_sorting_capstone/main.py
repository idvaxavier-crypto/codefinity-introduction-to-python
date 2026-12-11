# Lists of items and categories for slicing
items = "Bubblegum, Chocolate, Pasta"
categories = "Candy Aisle, Pasta Aisle"

#Slices of items
candy1 = items [10] #Bubblegum
candy2 = items [11:20] #chocolate
dry_goods = items [22:] #pasta

candy1 = "Bubblegum"
candy2 = "Chocolate"
dry_goods = "Pasta"

#Slices of categories
category1 = "Candy Aisle"
category2 = "Pasta Aisle"
category1 = categories[:11]
category2 = categories[13:]

#The prices of the products
bubblegum_price = "$1.50"
chocolate_price = "$2.00"
pasta_price = "$5.40"

print("We have " + candy1 + " for " + bubblegum_price + " in the " + category1)
print("We have " + candy2 + " for " + chocolate_price + " in the " + category1) 
print("We have " + dry_goods + " for " + pasta_price + " in the " + category2)



