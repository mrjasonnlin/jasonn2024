from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('account', '0004_user_sex'),
    ]

    operations = [
        migrations.AddField(
            model_name='user',
            name='avatar',
            field=models.ImageField(blank=True, null=True, upload_to='avatars/', verbose_name='相片'),
        ),
        migrations.AddField(
            model_name='user',
            name='bio',
            field=models.TextField(blank=True, null=True, verbose_name='自我介紹'),
        ),
    ]
