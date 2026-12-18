from django.db import models
from account.models import User


class Category(models.Model):
    name = models.CharField(max_length=64, unique=True, verbose_name='分類名稱')

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = '文章分類'
        verbose_name_plural = '文章分類'


class Article(models.Model):
    title = models.CharField(max_length=128, unique=True)
    content = models.TextField()
    pubDateTime = models.DateTimeField(auto_now_add=True)
    image_url = models.CharField(max_length=512, blank=True, verbose_name='圖片網址')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, blank=True, null=True, related_name='articles', verbose_name='分類')
    likes = models.ManyToManyField(User)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-pubDateTime']


class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.CharField(max_length=128)
    pubDateTime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.article.title + '-' + str(self.id)

    class Meta:
        ordering = ['pubDateTime']


