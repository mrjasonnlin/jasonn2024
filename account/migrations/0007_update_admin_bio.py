from django.db import migrations


def set_bio(apps, schema_editor):
    User = apps.get_model('account', 'User')
    for user in User.objects.filter(username='admin'):
        bio = (user.bio or '').strip()
        # Only replace when bio is empty or still just the name (duplicate display).
        if not bio or bio == (user.fullName or '').strip():
            user.bio = '用這個網站練習 Django，記錄老照片和生活小事。'
            user.save(update_fields=['bio'])


class Migration(migrations.Migration):
    dependencies = [('account', '0006_user_avatar_url')]
    operations = [migrations.RunPython(set_bio, migrations.RunPython.noop)]
