from django.db import models
from django.contrib.auth.models import User


class Categories(models.Model):
    category_name = models.CharField(max_length=70, verbose_name='Categories', unique=True)

    def str(self):
        return self.category_name


class Images(models.Model):
    image = models.ImageField(upload_to='images/')

    def str(self):
        return self.image.name  


class News(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название новости')
    text = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
    categories = models.ForeignKey(Categories, on_delete=models.CASCADE)
    image = models.ManyToManyField(Images)

    def str(self):
        return self.title


class Comments(models.Model):
    text = models.TextField(max_length=300, verbose_name='Коммент')
    created_at = models.DateField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    news = models.ForeignKey(News, on_delete=models.CASCADE)

    def str(self):
        return self.text
# Create your models here.
