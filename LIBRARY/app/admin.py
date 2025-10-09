
from django.contrib import admin

from .models import Bb, Author, Genre, BookInstance, Reviews


class BbAdmin(admin.ModelAdmin):
    list_display = ('pk','title', 'description', 'author', 'display_genre', 'year', 'edition', 'cover', 'image_img')
    list_display_links = ('title', 'author')
    search_fields = ('pk','title', 'author', 'client__username')

class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'id', 'client', 'due_back', 'status')
    list_filter = ('status', 'due_back')

    fieldsets = (
        (None, {
            'fields': ('book', 'id', 'client')
        }),
        ('Availability', {
            'fields': ('status', 'due_back')
        }),
    )

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'middle_name', 'date_of_birth', 'date_of_death')
    fields = ['first_name', 'last_name', 'middle_name', ('date_of_birth', 'date_of_death')]

class ReviewsAdmin(admin.ModelAdmin):
    list_display = ('description','grade','client','book')
    fields = ('description','grade','client','book')

admin.site.register(Bb, BbAdmin)
admin.site.register(Author, AuthorAdmin)
admin.site.register(Genre)
admin.site.register(BookInstance, BookInstanceAdmin)
admin.site.register(Reviews, ReviewsAdmin)


