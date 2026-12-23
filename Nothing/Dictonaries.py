people = [
    {"first_name": "James", "last_name": "Cosley III", "age": 49},
    {"first_name": "Lindsay", "last_name": "Cosley", "age": 47},
    {"first_name": "James", "last_name": "Cosley IV", "age": 14},
    {"first_name": "Savannah", "last_name": "Cosley", "age": 14}
]

for person in people:
    if person["first_name"] == "James":
        print(f"Hi, {person['first_name']} {person['last_name']}, you are {person['age']}. Nice to meet you.")
    elif person["first_name"] == "Lindsay":
        print(f"Hi, {person['first_name']} {person['last_name']}, you are {person['age']}. I hope that you are having a good day.")
    else:
        print(f"Hi, {person['first_name']} {person['last_name']}, you are {person['age']}. See you later!")