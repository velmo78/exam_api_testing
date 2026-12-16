from faker import Faker
import random
fake = Faker()

class DataGenerator:
    """для регистрации"""
    @staticmethod
    def email_generator():
        random_string = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=8))
        return f"lol{random_string}@gmail.com"

    @staticmethod
    def name_generator():
        return fake.name()

    @staticmethod
    def password_generator():
        return "Aa1!" + fake.pystr(min_chars=8, max_chars=12)


    """для фильма"""

    @staticmethod
    def movie_name_generator():
        return f"{fake.sentence(nb_words=2).strip()} 3 part"

    @staticmethod
    def movie_image_url_generator():
        return fake.image_url()

    @staticmethod
    def movie_price_generator():
        return fake.random_int(100,300)


    @staticmethod
    def movie_description_generator():
        return fake.sentence(nb_words=20)

    @staticmethod
    def movie_location_generator():
        return fake.random_element(["SPB","MSK"])

    @staticmethod
    def genre_id_generator():
        return fake.random_element([1,2,3,4,5,6,7,8,9,89])