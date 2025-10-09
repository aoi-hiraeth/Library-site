"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render
from django.http import HttpRequest
from .models import Bb
from .models import BookInstance
from .forms import ReviewsForm
from .models import Reviews
from django.contrib.auth.models import User
from django.db.models import Q # новый

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title':'Домашняя страница',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    usr = request.user.username
    bi = BookInstance.objects.filter(client__username__exact=usr)
    context = { 'bi' : bi, 'title':'Мои книги', 'year':datetime.now().year,}

    return render(
        request,
        'app/contact.html', context,
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'О сайте',
            'message':'Сайт библиотеки БГКЛП',
            'year':datetime.now().year,
        }
    )


def search(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    usr = request.user.username
    query = request.GET.get('q')
    bbs = Bb.objects.filter(
        Q(title__icontains=query) | Q(author__last_name__icontains=query)
    )
    numb = bbs.count()
    context = { 'bbs' : bbs, 'numb' : numb, 'title':'Поиск', 'message':'Страница поиска', 'year':datetime.now().year,}
    return render(
        request,
        'app/search.html', context,
    )

def books(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    bbs = Bb.objects.all()
    numb = bbs.count()
    context = { 'bbs' : bbs, 'numb' : numb, 'title':'Все книги', 'message':'', 'year':datetime.now().year,}
    return render(
        request,
        'app/books.html', context,
    )


def reviews(request):
    assert isinstance(request, HttpRequest)
    form = ReviewsForm()
    usr = request.user.username
    rev = Reviews.objects.filter(client__username__exact=usr)
    context = {'rev': rev}
    return render (
        request,
        'app/reviews.html', context,
    )