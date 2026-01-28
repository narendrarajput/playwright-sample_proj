import random
import string
import uuid
from datetime import datetime, timedelta


class RandomDataGenerator:
    FIRST_NAMES = [
        "John", "Jane", "Alex", "Emily", "Michael", "Olivia",
        "Daniel", "Sophia", "David", "Emma"
    ]

    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Brown", "Jones",
        "Miller", "Davis", "Garcia", "Rodriguez", "Wilson"
    ]

    DOMAINS = ["example.com", "test.com", "mail.com", "demo.com"]

    @staticmethod
    def random_first_name():
        return random.choice(RandomDataGenerator.FIRST_NAMES)

    @staticmethod
    def random_last_name():
        return random.choice(RandomDataGenerator.LAST_NAMES)

    @staticmethod
    def random_full_name():
        return f"{RandomDataGenerator.random_first_name()} {RandomDataGenerator.random_last_name()}"

    @staticmethod
    def random_email():
        name_part = f"{RandomDataGenerator.random_first_name().lower()}.{RandomDataGenerator.random_last_name().lower()}"
        domain = random.choice(RandomDataGenerator.DOMAINS)
        return f"{name_part}@{domain}"

    @staticmethod
    def random_phone_number():
        return ''.join(random.choices(string.digits, k=10))

    @staticmethod
    def random_address():
        number = random.randint(1, 9999)
        street = f"Street {random.randint(1, 100)}"
        return f"{number} {street}"

    @staticmethod
    def random_date(start="2000-01-01", end="2030-12-31"):
        start_date = datetime.strptime(start, "%Y-%m-%d")
        end_date = datetime.strptime(end, "%Y-%m-%d")
        delta = end_date - start_date
        random_days = random.randint(0, delta.days)
        return (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")

    @staticmethod
    def random_int(min_val=0, max_val=100):
        return random.randint(min_val, max_val)

    @staticmethod
    def random_uuid():
        return str(uuid.uuid4())

    @staticmethod
    def random_password(length=12):
        chars = string.ascii_letters + string.digits
        return ''.join(random.choices(chars, k=length))