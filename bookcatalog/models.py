"""
Модели для каталога книг.

Описание моделей:
- Genre  — жанр книги
- Author — автор книги
- Book   — книга (связана с автором и жанром через ForeignKey / ManyToMany)
"""

from django.db import models
from django.utils import timezone


class Genre(models.Model):
    """Жанр книги."""

    name = models.CharField('Название жанра', max_length=100)
    slug = models.SlugField('Слаг', unique=True)

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
        ordering = ['name']

    def __str__(self):
        return self.name


class Author(models.Model):
    """Автор книги."""

    first_name = models.CharField('Имя', max_length=100)
    last_name  = models.CharField('Фамилия', max_length=100)
    birth_year = models.PositiveSmallIntegerField('Год рождения', null=True, blank=True)
    bio        = models.TextField('Биография', blank=True)

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f'{self.last_name} {self.first_name}'

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'


class Book(models.Model):
    """Книга каталога."""

    STATUS_CHOICES = [
        ('available',    'Доступна'),
        ('reserved',     'Зарезервирована'),
        ('out_of_stock', 'Нет в наличии'),
    ]

    title       = models.CharField('Название', max_length=255)
    author      = models.ForeignKey(
        Author, on_delete=models.CASCADE,
        related_name='books', verbose_name='Автор'
    )
    genres      = models.ManyToManyField(
        Genre, blank=True,
        related_name='books', verbose_name='Жанры'
    )
    description = models.TextField('Описание', blank=True)
    year        = models.PositiveSmallIntegerField('Год издания')
    pages       = models.PositiveSmallIntegerField('Страниц', null=True, blank=True)
    price       = models.DecimalField('Цена (руб.)', max_digits=8, decimal_places=2, null=True, blank=True)
    rating      = models.FloatField('Рейтинг (0–5)', default=0.0)
    status      = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='available')
    created_at  = models.DateTimeField('Добавлено', default=timezone.now)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['-created_at']

    def __str__(self):
        return f'«{self.title}» — {self.author}'
