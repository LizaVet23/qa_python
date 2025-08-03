import pytest
from main import BooksCollector


class TestBooksCollector:

    
    def test_add_new_book_add_two_books(self, collector):
        
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_add_one_book_twice(self, collector):

        collector.add_new_book('Мастер и Маргарита')
        collector.add_new_book('Мастер и Маргарита')
        assert len(collector.get_books_genre()) == 1

    
    @pytest.mark.parametrize('book',['','Жизнь, необыкновенные и удивительные прик'])
    def test_add_new_book_add_bookname_with_wrong_number_of_characters(self, collector,book):

        collector.add_new_book(book)
        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_set_genre_for_existing_book(self, collector):

        collector.add_new_book('Гарри Поттер и Кубок Огня')
        collector.set_book_genre('Гарри Поттер и Кубок Огня','Фантастика')
        assert collector.get_book_genre('Гарри Поттер и Кубок Огня') == 'Фантастика'
    
    def test_set_book_genre_set_genre_for_non_existing_book(self, collector):

        collector.set_book_genre('Гарри Поттер и Кубок Огня','Фантастика')
        assert collector.get_book_genre('Гарри Поттер и Кубок Огня') != 'Фантастика'

    def test_set_book_genre_set_non_existing_genre_for_book(self, collector):

        collector.add_new_book('Гарри Поттер и Кубок Огня')
        collector.set_book_genre('Гарри Поттер и Кубок Огня','Роман')
        assert collector.get_book_genre('Гарри Поттер и Кубок Огня') == ''
    
    def test_set_book_genre_set_genre_for__non_existing_book(self, collector):

        collector.set_book_genre('Гарри Поттер и Кубок Огня','Роман')
        assert collector.get_books_genre() == {}

    def test_get_book_genre_get_from_book_title(self, collector): 

        collector.add_new_book('Этюд в багровых тонах')
        collector.set_book_genre('Этюд в багровых тонах','Детективы')
        assert collector.get_book_genre('Этюд в багровых тонах') == 'Детективы'

    
    @pytest.mark.parametrize('book1, book1_genre, book2, book2_genre, genre, expected',[
        ['Гнезда Химер. Хрокники Хугайды', 'Фантастика','Дюна','Фантастика', 'Фантастика', ['Гнезда Химер. Хрокники Хугайды','Дюна']],
        ['Кладбище домашних животных', 'Ужасы','Дюна','Фантастика', 'Ужасы',['Кладбище домашних животных']]
    ])
    def test_get_books_with_specific_genre_chek_existing_genre(self, collector, book1, book1_genre, book2, book2_genre, genre, expected):

        collector.add_new_book(book1)
        collector.set_book_genre(book1,book1_genre)
        collector.add_new_book(book2)
        collector.set_book_genre(book2,book2_genre)
        assert collector.get_books_with_specific_genre(genre) == expected

    @pytest.mark.parametrize('book1, book1_genre, book2, book2_genre, genre, expected',[
        ['Институт', 'Ужасы','Снеговик','Детективы', 'Комедии',[]],
        ['Парадокс','' ,'Снеговик','Детективы','' ,[]]
        ])
    
    def test_get_books_with_specific_genre_and_chek_non_existing_genre(self, collector, book1, book1_genre, book2, book2_genre, genre, expected):

        collector.add_new_book(book1)
        collector.set_book_genre(book1,book1_genre)
        collector.add_new_book(book2)
        collector.set_book_genre(book2,book2_genre)
        assert collector.get_books_with_specific_genre(genre) == expected


    def test_get_books_genre(self, collector):

        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_new_book('Мой любимый враг')
        collector.set_book_genre('Мой любимый враг','Комедии')

        assert collector.get_books_genre() == {'Рождество Эркюля Пуаро':'Детективы','Мой любимый враг':'Комедии'}

    def test_get_books_for_children_books_with_child_genre(self, collector):

        collector.add_new_book('Ходячий замок')
        collector.set_book_genre('Ходячий замок','Мультфильмы')
        collector.add_new_book('Гарри Поттер и Философский камень')
        collector.set_book_genre('Гарри Поттер и Философский камень','Фантастика')

        assert collector.get_books_for_children() == ['Ходячий замок','Гарри Поттер и Философский камень']

    def test_get_books_for_children_books_with_adult_genre(self, collector):

        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        assert collector.get_books_for_children() == []

    def test_add_book_in_favorites_add_one_book_twice(self, collector):


        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_book_in_favorites('Институт')
        collector.add_book_in_favorites('Институт')
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_add_book_in_favorites_book_not_in_booklist(self, collector):


        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_book_in_favorites('Мастер и Маргарита')
        assert len(collector.get_list_of_favorites_books()) == 0

    def test_add_book_in_favorites_book_book_in_booklist(self, collector):

        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_book_in_favorites('Институт')
        assert collector.get_list_of_favorites_books() == ['Институт']

    def test_delete_book_from_favorites_delete_existing_book(self, collector):

        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_book_in_favorites('Институт')
        collector.add_book_in_favorites('Рождество Эркюля Пуаро')
        collector.delete_book_from_favorites('Институт')
        assert collector.get_list_of_favorites_books() == ['Рождество Эркюля Пуаро']

    def test_delete_book_from_favorites_delete_non_existing_book(self, collector):

        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_book_in_favorites('Институт')
        collector.add_book_in_favorites('Рождество Эркюля Пуаро')
        collector.delete_book_from_favorites('Карандаш')
        assert collector.get_list_of_favorites_books() == ['Институт','Рождество Эркюля Пуаро']

    def test_get_list_of_favorites_books_get_list(self, collector):

        collector.add_new_book('Институт')
        collector.set_book_genre('Институт', 'Ужасы')
        collector.add_new_book('Рождество Эркюля Пуаро')
        collector.set_book_genre('Рождество Эркюля Пуаро','Детективы')
        collector.add_book_in_favorites('Институт')
        collector.add_book_in_favorites('Рождество Эркюля Пуаро')
        assert collector.get_list_of_favorites_books() == ['Институт','Рождество Эркюля Пуаро']









