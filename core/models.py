from django.db import models

# Create your models here.
from cloudinary.models import CloudinaryField

class Property(models.Model):
    PROPERTY_TYPE = [('residential','Residential'),('commercial','Commercial'),('corporate','Corporate')]
    title = models.CharField(max_length=200)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPE)
    location = models.CharField(max_length=200)
    price = models.CharField(max_length=100)  # text rakha hai kyunki "AED 2.5M starting" jaisa format ho sakta hai
    description = models.TextField()
    image = CloudinaryField('image')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    client_name = models.CharField(max_length=100)
    client_location = models.CharField(max_length=100)  # e.g. "Mumbai, India"
    message = models.TextField()
    rating = models.IntegerField(default=5)
    photo = CloudinaryField('image', blank=True, null=True)

    def __str__(self):
        return self.client_name

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True)  # icon class name ya emoji

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.submitted_at.date()}"

    from django.db import models
from cloudinary.models import CloudinaryField

class Property(models.Model):
    PROPERTY_TYPE = [('residential', 'Residential'), ('commercial', 'Commercial'), ('corporate', 'Corporate')]
    title = models.CharField(max_length=200)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPE)
    location = models.CharField(max_length=200)
    price = models.CharField(max_length=100)
    description = models.TextField()
    image = CloudinaryField('image')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    client_name = models.CharField(max_length=100)
    client_location = models.CharField(max_length=100)
    message = models.TextField()
    rating = models.IntegerField(default=5)
    photo = CloudinaryField('image', blank=True, null=True)

    def __str__(self):
        return self.client_name


class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.submitted_at.date()}"