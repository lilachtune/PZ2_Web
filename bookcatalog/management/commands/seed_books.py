"""
Команда для наполнения БД тестовыми данными.
Использование: python manage.py seed_books
"""

from django.core.management.base import BaseCommand
from bookcatalog.models import Genre, Author, Book
from django.utils import timezone
import datetime


class Command(BaseCommand):
    help = 'Наполняет БД тестовыми жанрами, авторами и книгами'

    def handle(self, *args, **options):
        self.stdout.write('Создаём жанры...')
        genres = {}
        genre_data = [
            ('Классика',    'klassika'),
            ('Фантастика',  'fantastika'),
            ('Детектив',    'detektiv'),
            ('Роман',       'roman'),
            ('Философия',   'filosofiya'),
        ]
        for name, slug in genre_data:
            g, _ = Genre.objects.get_or_create(slug=slug, defaults={'name': name})
            genres[slug] = g

        self.stdout.write('Создаём авторов...')
        authors_data = [
            {
                'first_name': 'Лев',
                'last_name':  'Толстой',
                'birth_year': 1828,
                'bio': (
                    'Великий русский писатель, мыслитель и просветитель. '
                    'Его произведения переведены на сотни языков и оказали '
                    'огромное влияние на мировую литературу.'
                ),
            },
            {
                'first_name': 'Фёдор',
                'last_name':  'Достоевский',
                'birth_year': 1821,
                'bio': (
                    'Классик мировой литературы, мастер психологической прозы. '
                    'Его романы посвящены вопросам морали, свободы и духовного поиска человека.'
                ),
            },
            {
                'first_name': 'Михаил',
                'last_name':  'Булгаков',
                'birth_year': 1891,
                'bio': (
                    'Русский советский писатель, драматург и театральный режиссёр. '
                    'Автор романа «Мастер и Маргарита».'
                ),
            },
            {
                'first_name': 'Айзек',
                'last_name':  'Азимов',
                'birth_year': 1920,
                'bio': (
                    'Американский писатель-фантаст и популяризатор науки. '
                    'Автор трёх законов робототехники и более 500 книг.'
                ),
            },
            {
                'first_name': 'Агата',
                'last_name':  'Кристи',
                'birth_year': 1890,
                'bio': (
                    'Королева детектива, автор 66 романов. '
                    'Её книги изданы тиражом более 2 миллиардов экземпляров.'
                ),
            },
        ]
        authors = {}
        for data in authors_data:
            a, _ = Author.objects.get_or_create(
                first_name=data['first_name'],
                last_name=data['last_name'],
                defaults={'birth_year': data['birth_year'], 'bio': data['bio']}
            )
            authors[data['last_name']] = a

        self.stdout.write('Создаём книги...')
        books_data = [
            {
                'title':       'Война и мир',
                'author':      'Толстой',
                'genres':      ['klassika', 'roman'],
                'description': (
                    'Эпический роман-хроника, описывающий события Отечественной войны 1812 года. '
                    'Охватывает судьбы сотен персонажей на фоне исторических событий. '
                    'Монументальный труд о человеке, любви и смысле истории.'
                ),
                'year':    1869,
                'pages':   1274,
                'price':   890.00,
                'rating':  4.8,
                'status':  'available',
            },
            {
                'title':       'Анна Каренина',
                'author':      'Толстой',
                'genres':      ['klassika', 'roman'],
                'description': (
                    'Роман о судьбе замужней женщины аристократического петербургского общества, '
                    'вступившей в любовную связь с молодым офицером Вронским. '
                    'Один из величайших романов мировой литературы.'
                ),
                'year':    1877,
                'pages':   864,
                'price':   650.00,
                'rating':  4.7,
                'status':  'available',
            },
            {
                'title':       'Преступление и наказание',
                'author':      'Достоевский',
                'genres':      ['klassika', 'detektiv'],
                'description': (
                    'Роман о молодом студенте Раскольникове, решившемся на убийство '
                    'ради проверки своей теории о «необыкновенных людях». '
                    'Глубочайшее исследование человеческой психологии и нравственности.'
                ),
                'year':    1866,
                'pages':   608,
                'price':   590.00,
                'rating':  4.9,
                'status':  'available',
            },
            {
                'title':       'Идиот',
                'author':      'Достоевский',
                'genres':      ['klassika'],
                'description': (
                    'История князя Мышкина — «положительно прекрасного человека» — '
                    'столкнувшегося с жестоким и несправедливым миром. '
                    'Философский роман о добре, красоте и человечности.'
                ),
                'year':    1869,
                'pages':   637,
                'price':   610.00,
                'rating':  4.6,
                'status':  'reserved',
            },
            {
                'title':       'Мастер и Маргарита',
                'author':      'Булгаков',
                'genres':      ['klassika', 'roman'],
                'description': (
                    'Фантастический роман, в котором дьявол Воланд со свитой '
                    'приезжает в советскую Москву. Переплетение современной и библейской '
                    'сюжетных линий. Гимн любви, творчеству и свободе духа.'
                ),
                'year':    1967,
                'pages':   480,
                'price':   720.00,
                'rating':  5.0,
                'status':  'available',
            },
            {
                'title':       'Фонд (Основание)',
                'author':      'Азимов',
                'genres':      ['fantastika'],
                'description': (
                    'Первая книга эпической саги о падении и возрождении галактической цивилизации. '
                    'Учёный Хари Сэлдон разрабатывает психоисторию — науку предсказания будущего. '
                    'Классика научной фантастики.'
                ),
                'year':    1951,
                'pages':   255,
                'price':   480.00,
                'rating':  4.7,
                'status':  'available',
            },
            {
                'title':       'Я, Робот',
                'author':      'Азимов',
                'genres':      ['fantastika'],
                'description': (
                    'Сборник рассказов о роботах и трёх законах робототехники. '
                    'Каждая история — философская головоломка о природе разума, '
                    'свободы и взаимоотношений человека и машины.'
                ),
                'year':    1950,
                'pages':   224,
                'price':   420.00,
                'rating':  4.5,
                'status':  'available',
            },
            {
                'title':       'Убийство в «Восточном экспрессе»',
                'author':      'Кристи',
                'genres':      ['detektiv'],
                'description': (
                    'Эркюль Пуаро оказывается в числе пассажиров поезда, '
                    'в котором происходит загадочное убийство. '
                    'Один из самых знаменитых детективных романов всех времён.'
                ),
                'year':    1934,
                'pages':   256,
                'price':   390.00,
                'rating':  4.8,
                'status':  'available',
            },
            {
                'title':       'Десять негритят',
                'author':      'Кристи',
                'genres':      ['detektiv'],
                'description': (
                    'Десять незнакомцев приглашены на уединённый остров, '
                    'где их начинают убивать одного за другим по стихотворению. '
                    'Признана лучшим детективным романом всех времён.'
                ),
                'year':    1939,
                'pages':   272,
                'price':   410.00,
                'rating':  4.9,
                'status':  'out_of_stock',
            },
        ]

        for bd in books_data:
            author = authors[bd['author']]
            book, created = Book.objects.get_or_create(
                title=bd['title'],
                author=author,
                defaults={
                    'description': bd['description'],
                    'year':        bd['year'],
                    'pages':       bd['pages'],
                    'price':       bd['price'],
                    'rating':      bd['rating'],
                    'status':      bd['status'],
                    'created_at':  timezone.now(),
                }
            )
            if created:
                for gs in bd['genres']:
                    book.genres.add(genres[gs])
                self.stdout.write(f'  ✓ Добавлена: {book.title}')
            else:
                self.stdout.write(f'  – Уже есть: {book.title}')

        self.stdout.write(self.style.SUCCESS('\nГотово! База данных наполнена тестовыми данными.'))
