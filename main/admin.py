from django.contrib import admin
from .models import Author, Book
from unfold.admin import ModelAdmin

@admin.register(Author)
class AuthorAdmin(ModelAdmin):
    list_display = ["name", "year", "email", "address"]
    search_fields = ["name", "email"]
    list_filter = ["year"]
    list_display_links = ["name", "year"]
    
@admin.register(Book)
class BookAdmin(ModelAdmin):
    list_display = ["title", "year", "genre", "author"]
    search_fields = ["title", "genre", "author__name"]
    list_display_links = ["title", "year"]
    list_filter = ["year", "author"]
    autocomplete_fields = ["author",]
