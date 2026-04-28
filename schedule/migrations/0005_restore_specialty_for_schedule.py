from django.db import migrations, models
import django.db.models.deletion


def fill_studentlesson_specialty(apps, schema_editor):
    Specialty = apps.get_model("schedule", "Specialty")
    StudentLesson = apps.get_model("schedule", "StudentLesson")

    default_specialty, _ = Specialty.objects.get_or_create(name="Не указано")
    StudentLesson.objects.filter(specialty__isnull=True).update(specialty=default_specialty)


class Migration(migrations.Migration):
    dependencies = [
        ("schedule", "0004_simplify_classes_remove_specialty"),
    ]

    operations = [
        migrations.CreateModel(
            name="Specialty",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200, unique=True, verbose_name="Специальность")),
            ],
            options={
                "verbose_name": "Специальность",
                "verbose_name_plural": "Специальности",
                "ordering": ("name",),
            },
        ),
        migrations.AddField(
            model_name="studentlesson",
            name="specialty",
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name="student_lessons", to="schedule.specialty", verbose_name="Специальность"),
        ),
        migrations.AddField(
            model_name="teacherlesson",
            name="specialty",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="teacher_lessons", to="schedule.specialty", verbose_name="Специальность"),
        ),
        migrations.RunPython(fill_studentlesson_specialty, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="studentlesson",
            name="specialty",
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="student_lessons", to="schedule.specialty", verbose_name="Специальность"),
        ),
    ]

