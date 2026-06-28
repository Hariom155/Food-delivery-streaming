import random
from datetime import datetime
from faker import Faker

fake = Faker("en_IN")

CITIES = [
    "Jaipur",
    "Delhi",
    "Mumbai",
    "Bengaluru",
    "Pune"
]

RESTAURANTS = [
    "Dominos",
    "Pizza Hut",
    "Burger King",
    "McDonald's",
    "KFC",
    "Biryani Blues",
    "Subway",
    "Haldiram"
]

FOOD_CATEGORIES = [
    "Pizza",
    "Burger",
    "Biryani",
    "Chinese",
    "North Indian",
    "South Indian",
    "Dessert"
]

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash"
]

ORDER_STATUS = [
    "PLACED",
    "CONFIRMED",
    "PREPARING",
    "OUT_FOR_DELIVERY"
]


def generate_order():
    return {
        "order_id": fake.uuid4(),
        "customer_id": random.randint(1000, 9999),
        "restaurant": random.choice(RESTAURANTS),
        "city": random.choice(CITIES),
        "food_category": random.choice(FOOD_CATEGORIES),
        "amount": round(random.uniform(150, 1200), 2),
        "payment_method": random.choice(PAYMENT_METHODS),
        "order_status": random.choice(ORDER_STATUS),
        "event_timestamp": datetime.utcnow().isoformat()
    }