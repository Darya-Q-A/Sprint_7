import random
import string

class GenerateRandom:
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
        
    @staticmethod
    def generate_courier_body():
        return {
            "login": GenerateRandom.generate_random_string(10),
            "password": GenerateRandom.generate_random_string(10),
            "firstName": GenerateRandom.generate_random_string(10)
        }

