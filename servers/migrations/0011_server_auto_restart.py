from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('servers', '0010_upnp'),
    ]

    operations = [
        migrations.AddField(
            model_name='server',
            name='auto_restart',
            field=models.BooleanField(default=False, help_text="Relancé après un plantage et au démarrage du Raspberry, sauf s'il a été arrêté depuis l'interface.", verbose_name='redémarrage automatique (unless-stopped)'),
        ),
    ]
