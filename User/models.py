from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.validators import MaxValueValidator
from django.db.models import Q
from django.urls import reverse
from django.utils.text import slugify
# Create your models here.


def _unique_slug(instance, value):
    max_length = instance._meta.get_field('slug').max_length
    base_slug = (slugify(value) or instance._meta.model_name)[:max_length]
    slug = base_slug
    suffix_number = 2

    while instance.__class__.objects.filter(slug=slug).exclude(pk=instance.pk).exists():
        suffix = f'-{suffix_number}'
        slug = f'{base_slug[:max_length - len(suffix)]}{suffix}'
        suffix_number += 1

    return slug


class User(AbstractUser):
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True, max_length=100)
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True)

class Branch(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, default='', max_length=60)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _unique_slug(self, self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Member(models.Model):
    name = models.CharField(max_length=100)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='members')
    slug = models.SlugField(unique=True, default='', max_length=60)
    BirthYear = models.PositiveIntegerField(validators=[MaxValueValidator(2024)])
    Picture_url = models.ImageField(blank=True, upload_to='Member_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _unique_slug(self, self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name}  {self.BirthYear}"
    