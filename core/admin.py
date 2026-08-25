from django.contrib import admin

# Register your models here.
from .models import Property, Testimonial, Service, ContactMessage

admin.site.register(Property)
admin.site.register(Testimonial)
admin.site.register(Service)
admin.site.register(ContactMessage)