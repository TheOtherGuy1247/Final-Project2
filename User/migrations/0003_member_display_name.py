from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('User', '0002_member_branch'),
    ]

    operations = [
        migrations.RenameField(
            model_name='member',
            old_name='name',
            new_name='user',
        ),
        migrations.AddField(
            model_name='member',
            name='name',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
    ]
