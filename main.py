import requests


class TestJoke:

    url="https://api.chucknorris.io/jokes"

    def _compare_status_code(self, result_status_code, expected_status_code):
        print(f"Полученный статус-код: {result_status_code}\n"
              f"Ожидаемый статус-код: {expected_status_code}")
        try:
            assert result_status_code == expected_status_code
            print("PASSED: Полученный статус-код совпадает с ожидаемым!")
        except AssertionError:
            print("FAILED: Полученный статус-код отличается от ожидаемого!")

    def _compare_category(self, result_category, expected_category):
        print(f"Полученая категория: {result_category}\n"
              f"Ожидаемая категория: {expected_category}")
        try:
            assert result_category == expected_category
            print("PASSED: Полученная категория совпадает с ожидаемой!")
        except AssertionError:
            print("FAILED: Полученная категория отличается от ожидаемой!")

    def _test_create_random_joke(self, category, expected_status_code):
        request_url = f"{self.url}/random?category={category}"
        print(f"URL: {request_url}")
        response = requests.get(request_url)
        print(f"RESPONSE:\n{response.json()}")

        # Сравниваем полученный стату-код с ожидаемым.
        self._compare_status_code(response.status_code, expected_status_code)

        return response

    def test_create_random_joke_positive(self, category, expected_status_code):
        print("\nSTART POSITIVE TEST")
        # Выполняем запрос, проверяем статус код и получаем ответ.
        response = self._test_create_random_joke(category, expected_status_code)

        # Сравниваем полученную категория с переданной в запросе.
        response_category = response.json().get('categories')[0]
        self._compare_category(response_category, category)

        print(f"ШУТКА: {response.json().get('value')}")

    def get_categories(self):
        return requests.get(f"{self.url}/categories").json()


test_joke = TestJoke()
categories = test_joke.get_categories()

# Выполняем тест и запрашиваем шутку по всем категориям.
for category in categories:
    test_joke.test_create_random_joke_positive(category, 200)