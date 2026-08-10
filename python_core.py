raw_books = [ 
{"book_code": "B301", "type": "Công nghệ", "price": 120000, "status": "available"}, 
{"book_code": " b101 ", "type": "Kinh tế", "price": 50000, "status": "available"}, 
{"book_code": "B202", "type": "Văn học", "price": 250000, "status": "borrowed"}, 
{"book_code": "B102", "type": "Kinh tế", "price": 60000, "status": "maintenance"}, 
{"book_code": "B302", "type": "Công nghệ", "price": 150000, "status": "available"} 
] 

def seach_book(arr, target: int, status: str) -> int:
    for item in arr:
        if item["price"] <= target:
            return item
    return -1

print(seach_book(raw_books,120000,"available"))


def sort_books_by_price_desc(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j]["price"] < arr[j + 1]["price"]:
                arr[j]['price'], arr[j + 1]["price"] = arr[j + 1]["price"], arr[j]["price"]
                swapped = True
        if not swapped:
            break
    return arr

print(sort_books_by_price_desc(raw_books))