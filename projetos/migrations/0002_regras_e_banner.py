import django.core.validators
import projetos.validators
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("projetos", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="projeto",
            name="titulo",
            field=models.CharField(
                max_length=120,
                unique=True,
                validators=[django.core.validators.MinLengthValidator(10)],
                verbose_name="título",
            ),
        ),
        migrations.AlterField(
            model_name="projeto",
            name="resumo",
            field=models.TextField(
                validators=[projetos.validators.validar_minimo_palavras],
                verbose_name="resumo",
            ),
        ),
        migrations.AlterField(
            model_name="integrante",
            name="matricula",
            field=models.CharField(
                max_length=14,
                validators=[
                    django.core.validators.MinLengthValidator(14),
                    django.core.validators.MaxLengthValidator(14),
                ],
                verbose_name="matrícula",
            ),
        ),
        migrations.AddField(
            model_name="projeto",
            name="banner",
            field=models.ImageField(
                blank=True,
                null=True,
                upload_to="banners/",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        ["jpg", "jpeg", "png"]
                    ),
                    projetos.validators.validar_tamanho_arquivo,
                ],
                verbose_name="banner",
            ),
        ),
    ]
