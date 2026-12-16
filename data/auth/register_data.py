from utils.data_generator import DataGenerator

def get_register_payload():
    password = DataGenerator.password_generator()
    return {
        "email": DataGenerator.email_generator(),
        "fullName": DataGenerator.name_generator(),
        "password": password,
        "passwordRepeat": password
    }