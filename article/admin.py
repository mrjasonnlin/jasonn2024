from django.contrib import admin
from article.models import Article, Category, Comment


class CommentAdmin(admin.ModelAdmin):
    list_display = ['article', 'user', 'content', 'pubDateTime']
    list_display_links = ['article']
    list_filter = ['article', 'pubDateTime']
    search_fields = ['content', 'user__fullName', 'user__username']
    list_editable = ['content']

    class Meta:
        model = Comment


class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'pubDateTime']
    list_filter = ['category']


admin.site.register(Category)
admin.site.register(Article, ArticleAdmin)
admin.site.register(Comment, CommentAdmin)
