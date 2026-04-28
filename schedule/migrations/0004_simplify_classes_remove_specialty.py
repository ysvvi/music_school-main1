from django.db import migrations, models


def merge_class_groups_by_name(apps, schema_editor):
    ClassGroup = apps.get_model("schedule", "ClassGroup")
    StudentLesson = apps.get_model("schedule", "StudentLesson")
    TeacherLesson = apps.get_model("schedule", "TeacherLesson")

    from django.db.models import Count

    duplicates = (
        ClassGroup.objects.values("name")
        .annotate(cnt=Count("id"))
        .filter(cnt__gt=1)
        .values_list("name", flat=True)
    )

    for name in duplicates:
        ids = list(ClassGroup.objects.filter(name=name).order_by("id").values_list("id", flat=True))
        if len(ids) < 2:
            continue
        primary_id, duplicate_ids = ids[0], ids[1:]

        StudentLesson.objects.filter(class_group_id__in=duplicate_ids).update(class_group_id=primary_id)
        TeacherLesson.objects.filter(class_group_id__in=duplicate_ids).update(class_group_id=primary_id)
        ClassGroup.objects.filter(id__in=duplicate_ids).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("schedule", "0003_ensure_schedule_columns"),
    ]

    operations = [
        migrations.RunPython(merge_class_groups_by_name, migrations.RunPython.noop),
        migrations.RemoveConstraint(
            model_name="classgroup",
            name="uniq_class_in_specialty",
        ),
        migrations.RemoveField(
            model_name="studentlesson",
            name="specialty",
        ),
        migrations.RemoveField(
            model_name="classgroup",
            name="specialty",
        ),
        migrations.RemoveField(
            model_name="teacherlesson",
            name="specialty",
        ),
        migrations.DeleteModel(
            name="Specialty",
        ),
        migrations.AlterField(
            model_name="classgroup",
            name="name",
            field=models.CharField(max_length=100, unique=True, verbose_name="Класс"),
        ),
        migrations.AlterModelOptions(
            name="classgroup",
            options={"ordering": ("name",), "verbose_name": "Класс", "verbose_name_plural": "Классы"},
        ),
    ]
