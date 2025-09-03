from django.shortcuts import render
from django.core.paginator import Paginator
from .models import *

# Create your views here.
def index(request):
    songs = Song.objects.all().order_by('id')   
    paginator = Paginator(songs, 1)             
    page_number = request.GET.get('page')       
    page_obj = paginator.get_page(page_number)
    return render(request, 'index.html', {'page_obj': page_obj})