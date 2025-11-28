def check_month(month: int):
    # Проверка номера месяца на время года
    if (month == 12) or (month == 1) or (month == 2):
        result = "Зима"
    elif (month == 3) or (month == 4) or (month == 5):
        result = "Весна"
    elif (month == 6) or (month == 7) or (month == 8):
        result = "Лето"
    elif (month == 9) or (month == 10) or (month == 11):
        result = "Осень"
    else:
        result = "Некорректный номер месяца"
    return result

def check_email(email: str) -> bool:
    # Проверка email на корректность
    if '@' in email and '.' in email and ' ' not in email:
        result = True
    else:
        result = False
    return result

def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    return b ** 2 - 4 * a * c

def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    d = discriminant(a, b, c)
    if d < 0:
        return 'корней нет'
    elif d == 0:
        x1 = -b / (2 * a)
        return f"{x1}"
    else:
        x1 = (-b + d ** 0.5) / (2 * a)
        x2 = (-b - d ** 0.5) / (2 * a)
        return f"{x1} {x2}"

def create_folder_on_yandex_disk(folder_name):
    # Функция для создания папки на Яндекс диске
    import requests
    # Ввести OAuth-токен API Яндекс.Диска
    token = input('Введите токен: ')
    # folder_name = input('Введите имя папки: ')
    headers = {'Authorization': token}
    yd_url = 'https://cloud-api.yandex.net/v1/disk/resources'
    params = {'path': folder_name}

    response = requests.put(yd_url, params=params, headers=headers)
    return response.status_code

if __name__ == '__main__':
    result = create_folder_on_yandex_disk('netology')
    if result == 201:
        print('Папка успешно создана', result)
    else:
        print('Папка не создана', result)