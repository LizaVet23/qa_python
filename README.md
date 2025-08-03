# qa_python
В файле conftest.py сожержится фикстура для создания объекта класса BooksCollector

В Файле Tests.py содежатся методы для теститования методов класса BooksCollector

### 1. Метод Класса `add_new_book`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_add_new_book_add_two_books` |Проверка недобавления двух книг в словарь|
|`test_add_new_book_add_one_book_twice`|Проверка добавления книги в словарь дважды|
|`test_add_new_book_add_bookname_with_wrong_number_of_characters`|Проверка не добавления книг с количеством символов в названии не входящими в норму(0, 41) |

### 2. Метод Класса `set_book_genre`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_set_book_genre_set_genre_for_existing_book`|Проверка добавления жанра в существующую книгу|
|`test_set_book_genre_set_genre_for_non_existing_book`|Проверка не добавления жанра в несуществующую книгу|
|`test_set_book_genre_set_non_existing_genre_for_book`|Проверка не добавления существующей книге, несуществующий жанр|
|`test_set_book_genre_set_genre_for__non_existing_book`|Проверка не добавления  несуществующей книге, несуществующий жанр|

### 3. Метод класса `get_book_genre`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_get_book_genre_get_from_book_title`|Проверка выводв жанра книги по ее названию|

### 4. Метод класса `get_books_with_specific_genre`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_get_books_with_specific_genre_chek_existing_genre`|Проверка вывода списка названий книг с определенным жанром|
|`test_get_books_with_specific_genre_and_chek_non_existing_genre`|Проверка вывода пустого списка названий книг при отсутствии книг с выбранным жанром|

### 5. Метод класса `get_books_genre`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_get_books_genre`|Проверка получения словаря `books_genre` |

### 6. Метод класса `get_books_for_children`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_get_books_for_children_books_with_child_genre`|Проверка вывода доступных для детей книг|
|`test_get_books_for_children_books_with_adult_genre`|Проверка невывода книг недоступных для детей|

### 7. Метод класса `add_book_in_favorites`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_add_book_in_favorites_add_one_book_twice`| Проверка недобавления в избранное одной книги дважды |
|`test_add_book_in_favorites_book_not_in_booklist`|Добавление в избранное книги,которая отсутствует в словаре `books_genre`|
|`test_add_book_in_favorites_book_book_in_booklist`|Проверка добавления в избранное книги |

### 8. Метод класса `delete_book_from_favorites`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_delete_book_from_favorites_delete_existing_book`|Провека удаления книги находящейся в избранном|
|`test_delete_book_from_favorites_delete_non_existing_book`|Провека удаления несуществующей книги|

### 9. Метод класса `get_list_of_favorites_books`.

| Метод | Описание     |
|:-------------:|:---------------:|
|`test_get_list_of_favorites_books_get_list`|Проверка получения списка избранных книг|

