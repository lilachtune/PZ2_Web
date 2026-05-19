"""
Представления (views) каталога книг.
"""

from django.shortcuts import render, get_object_or_404
from .models import Book, Author, Genre


def book_list(request):
    """Главная страница — список всех книг с фильтрацией по жанру."""
    genre_slug = request.GET.get('genre')
    books  = Book.objects.select_related('author').prefetch_related('genres')
    genres = Genre.objects.all()

    active_genre = None
    if genre_slug:
        active_genre = get_object_or_404(Genre, slug=genre_slug)
        books = books.filter(genres=active_genre)

    context = {
        'books':        books,
        'genres':       genres,
        'active_genre': active_genre,
        'page_title':   'Каталог книг',
    }
    return render(request, 'bookcatalog/book_list.html', context)


def book_detail(request, pk):
    """Страница детальной информации о книге."""
    book = get_object_or_404(
        Book.objects.select_related('author').prefetch_related('genres'),
        pk=pk
    )
    context = {
        'book':       book,
        'page_title': f'«{book.title}»',
    }
    return render(request, 'bookcatalog/book_detail.html', context)


def author_list(request):
    """Список авторов с аннотацией количества книг."""
    from django.db.models import Count
    authors = Author.objects.annotate(book_count=Count('books')).order_by('last_name')
    context = {
        'authors':    authors,
        'page_title': 'Авторы',
    }
    return render(request, 'bookcatalog/author_list.html', context)
