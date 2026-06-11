from faker import Faker

faker = Faker()

def generate_random_credentials():
    email = faker.email()
    password = faker.password(length=6, special_chars=True, digits=True)
    return email, password