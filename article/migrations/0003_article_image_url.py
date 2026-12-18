from django.db import migrations, models


def seed_old_photo(apps, schema_editor):
    Category = apps.get_model('article', 'Category')
    Article = apps.get_model('article', 'Article')
    category, _ = Category.objects.get_or_create(name='老照片')
    Article.objects.get_or_create(
        title='老照片修復：磚牆前的合影',
        defaults={
            'content': '這是老照片分類的第一篇。原本的黑白照片經過修復、彩色化與清晰化，磚牆、衣服與家人的神情都重新有了顏色。顏色為修復時推測，之後會慢慢把更多老照片整理進來。',
            'category': category,
            'image_url': '/article/photo/old-photo-1.jpg',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('article', '0002_category')]
    operations = [
        migrations.AddField(model_name='article', name='image_url', field=models.CharField(blank=True, max_length=512, verbose_name='圖片網址')),
        migrations.RunPython(seed_old_photo, migrations.RunPython.noop),
    ]
