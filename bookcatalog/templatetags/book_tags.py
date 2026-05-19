"""
Кастомные теги и фильтры шаблонов для каталога книг.
Файл: bookcatalog/templatetags/book_tags.py

Подключение в шаблоне: {% load book_tags %}

────────────────────────────────────────────────────────────────────────
ПРОСТЫЕ ТЕГИ (simple_tag) — 2 шт.:
  1. star_rating  — отображает рейтинг в виде звёзд (★★★☆☆)
  2. current_year — возвращает текущий год (для футера)

ФИЛЬТРЫ (filter) — 1 шт.:
  3. rubles       — форматирует цену: 1234.5 → «1 234,50 ₽»
────────────────────────────────────────────────────────────────────────
"""

from datetime import datetime
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


# ──────────────────────────────────────────────────────────────────────
# 1. simple_tag: star_rating
#    Принимает рейтинг (float 0–5), возвращает HTML со звёздами.
#    Пример: {% star_rating book.rating %}
# ──────────────────────────────────────────────────────────────────────
@register.simple_tag
def star_rating(rating):
    """Отображает рейтинг в виде заполненных и пустых звёзд."""
    try:
        rating = float(rating)
    except (ValueError, TypeError):
        rating = 0.0

    full  = int(rating)
    empty = 5 - full

    stars = '<span class="stars">'
    stars += '<span class="star full">★</span>' * full
    stars += '<span class="star empty">☆</span>' * empty
    stars += f'<span class="rating-num">({rating:.1f})</span>'
    stars += '</span>'
    return mark_safe(stars)


# ──────────────────────────────────────────────────────────────────────
# 2. simple_tag: current_year
#    Возвращает текущий год (int).
#    Пример: {% current_year %}
# ──────────────────────────────────────────────────────────────────────
@register.simple_tag
def current_year():
    """Возвращает текущий год — удобно для футера (© 2026)."""
    return datetime.now().year


# ──────────────────────────────────────────────────────────────────────
# 3. filter: rubles
#    Форматирует число как денежную сумму в рублях.
#    Пример: {{ book.price|rubles }}  →  «1 234,50 ₽»
# ──────────────────────────────────────────────────────────────────────
@register.filter(name='rubles')
def rubles(value):
    """Форматирует цену в рубли: 1234.5 → '1 234,50 ₽'."""
    if value is None:
        return '—'
    try:
        value = float(value)
        integer_part = int(value)
        fractional   = round((value - integer_part) * 100)
        formatted = f'{integer_part:,}'.replace(',', '\u00a0')  # неразрывный пробел
        return f'{formatted},{fractional:02d}\u00a0₽'
    except (ValueError, TypeError):
        return str(value)
