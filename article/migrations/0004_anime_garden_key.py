from django.db import migrations

def create_post(apps, schema_editor):
    Category = apps.get_model('article', 'Category')
    Article = apps.get_model('article', 'Article')
    cat, _ = Category.objects.get_or_create(name='動漫系列')
    Article.objects.get_or_create(
        title='動漫系列：花園鑰匙（八集收藏）',
        defaults={'content': '一張相片，變成了一部八集小動漫。\n\n她站在白色柱廊下，花飾路燈亮起，掉下一把古銅鑰匙。鑰匙上浮現「往花園走」，她穿過拱門，走進四季同時盛開的花園。噴泉裡，年輕時的她遞出一張舊照片——那是全家在老屋前的合影。最後，她把照片裱好，掛上客廳的牆。\n\n第一集：白色柱廊下的午後\n第二集：從花裡掉下的鑰匙\n第三集：往花園走\n第四集：四季同開的花園\n第五集：噴泉裡的年輕倒影\n第六集：水面遞來的舊照片\n第七集：老屋前的全家福\n最終集：掛上客廳的那張照片\n\n每一集的劇情轉折，都是我自己選的。原來一張相片，真的可以打開一個新世界。', 'category': cat, 'image_url': '/article/photo/anime-garden-key.jpg'},
    )

class Migration(migrations.Migration):
    dependencies = [('article', '0003_article_image_url')]
    operations = [migrations.RunPython(create_post, migrations.RunPython.noop)]
