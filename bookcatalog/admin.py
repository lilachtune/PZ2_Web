from django.contrib import admin
from .models import Genre, Author, Book


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display  = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display  = ('last_name', 'first_name', 'birth_year')
    search_fields = ('last_name', 'first_name')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display   = ('title', 'author', 'year', 'price', 'rating', 'status')
    list_filter    = ('status', 'genres', 'year')
    search_fields  = ('title', 'author__last_name')
    filter_horizontal = ('genres',)
