from django.shortcuts import render

# Create your views here.
from .models import Property

def home(request):
    featured_properties = Property.objects.filter(is_featured=True)[:3]
    return render(request, 'core/home.html', {'featured_properties': featured_properties})