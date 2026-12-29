from django.db import migrations

def create_post(apps, schema_editor):
    Category = apps.get_model('article', 'Category')
    Article = apps.get_model('article', 'Article')
    cat, _ = Category.objects.get_or_create(name='老照片')
    Article.objects.get_or_create(
        title='老照片修復：草帽肖像',
        defaults={
            'content': '這是「老照片」分類的第二篇。\n\n上面是修復前後對照：左邊是原本的黑白照片，右邊是彩色化、清晰化之後的版本。草帽、背心與手錶都保留下來，顏色是修復時的推測重建，不一定是當年真正的顏色。\n\n把老照片一張一張修回來，慢慢累積成一個故事集。',
            'category': cat,
            'image_url': '/article/photo/old-photo-2.jpg',
        },
    )

class Migration(migrations.Migration):
    dependencies = [('article', '0004_anime_garden_key')]
    operations = [migrations.RunPython(create_post, migrations.RunPython.noop)]
