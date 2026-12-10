users = [
    {"id": 1, "name": "Alex", "age": 25, "active": True},
    {"id": 2, "name": "Max", "age": 17, "active": False},
    {"id": 3, "name": "John", "age": 30, "active": True},
    {"id": 4, "name": "Kate", "age": 16, "active": True},
    {"id": 5, "name": "Anna", "age": 22, "active": False}
]

def get_active_names(users):
    active_names = [user["name"] for user in users if user["active"]]
    return active_names

def get_adult_users(users):
    adult_users = [user for user in users if user["age"] > 18]
    return adult_users

def get_users_by_id(users):
    users_by_id = {user["id"]: user["name"] for user in users}
    return users_by_id

def get_unique_ages(users):
    unique_ages = [user["age"] for user in users]
    return unique_ages

def check_all_adults(users):
    is_adults = all([user["age"] > 18 for user in users])
    return is_adults

def check_any_active(users):
    active_users = any([user["active"] for user in users])
    return active_users

def generate_even_numbers(limit):
    even_numbers = [number for number in range(1, limit + 1) if number % 2 == 0]
    return even_numbers

print(generate_even_numbers(10))
