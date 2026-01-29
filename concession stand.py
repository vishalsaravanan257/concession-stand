# concessions stand program 

menu = {"pizza": 3.99,
        "burger":5.00,
        "nachos":3.00,
        "fries":4.99,
        "shake":2.99,
        "soda":1.99,
        "donut":1.99,
        "pretzel":2.99,
        "fish and chips": 10.00,
        }

cart = []
total = 0


print("-------your menu ------")

for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("------------------")


while True:
    food = input("select your item (q to quit): ").lower()
   
    if food == "q":
        break

    elif menu.get(food) is not None:
        cart.append(food)

'''print("------YOUR ORDER ------")
for item in cart:
    print(item)
#print("------------------")'''

#print("------ YOUR ORDER/TOTAL -----")

'''for food in cart:
    total += menu.get(food)
    print(f"{food:10}{values:.2f}",end=" ")
    print()
    
'''
print("------ YOUR ORDER/TOTAL -----")
for food in cart:
    price = menu[food]
    total += price
    print(f"{food:15} ${price:.2f}")
print()
print(f"Your Total is ${total:.2f}")


    






