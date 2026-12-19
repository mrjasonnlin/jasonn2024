from django.db import migrations, models


def set_profile(apps, schema_editor):
    User = apps.get_model('account', 'User')
    User.objects.filter(username='admin').update(avatar_url='/article/photo/profile.jpg')


class Migration(migrations.Migration):
    dependencies = [('account', '0005_user_avatar_bio')]
    operations = [
        migrations.AddField(model_name='user', name='avatar_url', field=models.CharField(blank=True, max_length=512, verbose_name='相片網址')),
        migrations.RunPython(set_profile, migrations.RunPython.noop),
    ]
