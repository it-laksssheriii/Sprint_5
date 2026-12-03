import random

USER_NAME = 'Valeria1'

FIRST_NAME = 'Valeria'
LAST_NAME = 'Stetsko'
COHORT = '58'


def generate_email():
    number = random.randint(100, 999)
    return f'{FIRST_NAME}{LAST_NAME}{COHORT}{number}@yandex.ru'


def generate_password(length=8):
    password = ''
    for i in range(length):
        password = password + str(random.randint(0, 9))
    return password
