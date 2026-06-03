jenny = {"title": "Jennifer's Diary", "author": "Jennifer Chuks", "year": 2024, "price": "20$"}
print(f"The author of this book is: {jenny["author"]}")

# updating the price

jenny["price"] = "30$"
print(f"The price of the book is: {jenny["price"]}")

jenny["in_stock"] = True
print(f"Is the book available?: {jenny["in_stock"]}")

print(f"All you need to know about my book: {jenny}")