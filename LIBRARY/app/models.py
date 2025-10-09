"""
Definition of models.
"""
from django.db import models
from django.contrib.auth.models import User
import datetime
import uuid

# Create your models here.
class Bb(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    year = models.IntegerField(verbose_name='Год')
    edition = models.CharField(max_length=100, verbose_name='Издание')
    cover = models.ImageField(upload_to='books', blank=True, help_text='150x150px', verbose_name="Ссылка картинки")
    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True, verbose_name='Автор')
    genre = models.ManyToManyField('Genre', help_text="Выберите жанр", verbose_name='Жанр')
    # ManyToManyField used because genre can contain many books. Books can cover many genres.
    # Genre class has already been defined so we can specify the object above.

    # Вывод картинок в админке!
    def image_img(self):
        if self.cover:
            from django.utils.safestring import mark_safe
            return mark_safe(u'<a href="{0}" target="_blank"><img src="{0}" width="100"/></a>'.format(self.cover.url))
        else:
            return '(Нет изображения)'
    image_img.short_description = 'Картинка'
    image_img.allow_tags = True
    
    def display_genre(self):
         """
         Creates a string for the Genre. This is required to display genre in Admin.
         """
         return ', '.join([ genre.name for genre in self.genre.all()[:3] ])
    
    display_genre.short_description = 'Жанр'

    def __str__(self):
        """
        String for representing the Model object.
        """
        return self.title+'_'+str(self.pk)

    class Meta:
        verbose_name_plural = 'Книги'
        verbose_name = 'Книга'
        ordering = ['-year']


class Genre(models.Model):
    """
    Model representing a book genre (e.g. Science Fiction, Non Fiction).
    """
    name = models.CharField(max_length=200, help_text="введите жанр", verbose_name='Имя жанра')

    def __str__(self):
        """
        String for representing the Model object (in Admin site etc.)
        """
        return self.name

    class Meta:
        verbose_name_plural = 'Жанры'
        verbose_name = 'Жанр'



class Author(models.Model):
    """
    Model representing an author.
    """
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    middle_name = models.CharField(max_length=100, verbose_name='Отчество', null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    date_of_death = models.DateField(null=True, blank=True, verbose_name='Дата смерти')

    def get_absolute_url(self):
        """
        Returns the url to access a particular author instance.
        """
        return reverse('author-detail', args=[str(self.id)])


    def __str__(self):
        """
        String for representing the Model object.
        """
        return '%s, %s' % (self.last_name, self.first_name)

    class Meta:
        verbose_name_plural = 'Авторы'
        verbose_name = 'Автор'


class BookInstance(models.Model):
    """
    Model representing a specific copy of a book (i.e. that can be borrowed from the library).
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, help_text="Уникальное ID книги")
    book = models.OneToOneField('Bb', on_delete=models.SET_NULL, null=True)
    client = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, blank=True, verbose_name="Клиент")
    due_back = models.DateField(null=True, blank=True, verbose_name='Дата возрата')
    LOAN_STATUS = (
        ('н', 'Недоступна'),
        ('В', 'Выдана'),
        ('д', 'Доступна'),
        ('з', 'Зарезервирована'),
    )

    status = models.CharField(max_length=1, choices=LOAN_STATUS, blank=True, default='m', help_text='Доступность книги')


    class Meta:
        verbose_name_plural = 'Состояния книг'
        verbose_name = 'Состояние книги'
        ordering = ["due_back"]


    def __str__(self):
        """
        String for representing the Model object
        """
        return '%s (%s)' % (self.id,self.book.title)

class Reviews(models.Model):
    description = models.TextField( verbose_name="Описание")
    grades = (('П','Положительный'), ('О','Отрицательный'))
    grade = models.CharField(max_length=1, choices=grades, blank=False, verbose_name="Оценка")
    client = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, blank=True, verbose_name="Клиент")
    book = models.ForeignKey('Bb', null=True, on_delete=models.SET_NULL, blank=True)
    
    class Meta:
        verbose_name_plural = 'Рецензии'
        verbose_name = 'Рецензия'
        ordering = ["client"]


    def __str__(self):
        """
        String for representing the Model object
        """
        return '%s (%s)' % (self.book.title, self.client.first_name)