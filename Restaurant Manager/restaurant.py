import json

def get_rating(reviews):
    rating = 5
    if reviews:  # [3,4,5,1,4,5]
        rating = sum(reviews) // len(reviews)
    return '⭐' * rating

with open("Restaurant Manager/menu.json", "r") as f:
    data = json.load(f)    # dictionary
items = data.get("items", [])    # list of dictionaries

print("-"*65)
print("Welcome To FOODIE NATION!")
print("-"*65)
name = input("Please Enter Your Name: ")
print("-"*65)

while (True):
    print("Please Select: ")
    print("1. Show Menu")
    print("2. Order Food")
    print("3. Add Items")
    print("4. Add Rating")
    print("5. Exit")
    print("-"*65)

    choice = int(input("Enter Option: "))
    print("-"*65)
    if (choice == 1):
        print("ID\tName\t\t\tPrice\tRating")
        for item in items:    # taking one dictionary at a time as element of list
            print(f"{item['id']}\t{item['name']}\t\t{item['price']}\t{get_rating(item['reviews'])}")
        print("-"*65)
    elif (choice == 2):
        ordered_items = {}
        order_id = input("Enter ID of items: ")    # enter ids in string format seperated by space
        order_items = order_id.split(" ")    # split the string of ids into a list of ids
        print("-"*65)
        print("\t\tName of Customer: ", name)
        print("-"*65)
        print("ID\t\tName\t\tPrice\tQuantity\tAmount")
        print("-"*65)
        amt = 0
        for order_item in order_items:
            for item in items:
                if (item['id'] == int(order_item)):
                    if order_item in ordered_items:
                        ordered_items[order_item]['quantity'] += 1
                    else:
                        ordered_items[order_item] = item
                        ordered_items[order_item]['quantity'] = 1
                    break
        for item in ordered_items:
            name = ordered_items[item]['name']
            price = ordered_items[item]['price']
            quantity = ordered_items[item]['quantity']
            amount = price * quantity
            print(f'{item}\t{name}\t\t{price}\t{quantity}\t\t{amount}')
            amt += amount
        print("-"*65)
        print("\t\tTotal Items:", len(order_items))
        print("\t\tTotal amount is:", amt)
        print("-"*65)
    elif (choice == 3):
        name = input("Enter the name of the item: ")
        price = int(input("Enter the price of the item: "))
        item_type = input("veg or non-veg: ")
        if (item_type == "veg"):
            item_type = True
        else:
            item_type = False
        items.append({ "id": len(items)+1, 
                      "name": name, 
                      "price": price, 
                      "type": item_type, 
                      "reviews": []})
        data['items'] = items    # adding new item in dictionary
        with open( "Restaurant Manager/menu.json", "w") as f:
            json.dump(data,f)
            print("Item Added Successfully!")
    elif (choice == 4):
        item_id = int(input('Enter the item id: '))  
        rating = int(input('Give your rating 1-5: '))  
        for i, item in enumerate(items):  
            if item['id'] == item_id:  
                items[i]['reviews'].append(rating)  
                break  
        print('Thank you. Your rating is recorded.')  

    elif (choice == 5):
        data['items'] = items    
        with open( "Restaurant Manager/menu.json", "w") as f:
            json.dump(data,f)
        print("Thank You For Visiting FOODIE NATION!")
        print("-"*65)
        break