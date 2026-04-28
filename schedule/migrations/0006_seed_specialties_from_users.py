from django.db import migrations


def seed_specialties_from_users(apps, schema_editor):
    Specialty = apps.get_model("schedule", "Specialty")
    AllowedStudent = apps.get_model("users", "AllowedStudent")
    AllowedTeacher = apps.get_model("users", "AllowedTeacher")
    StudentProfile = apps.get_model("users", "StudentProfile")
    TeacherProfile = apps.get_model("users", "TeacherProfile")

    values = set()
    for model in (AllowedStudent, AllowedTeacher, StudentProfile, TeacherProfile):
        for v in model.objects.values_list("specialty", flat=True):
            if v is None:
                continue
            v = v.strip()
            if not v or v.lower() == "не указано":
                continue
            values.add(v)

    for name in sorted(values):
        Specialty.objects.get_or_create(name=name)


class Migration(migrations.Migration):
    dependencies = [
        ("users", "0003_remove_allowedstudent_parent_phone_and_more"),
        ("schedule", "0005_restore_specialty_for_schedule"),
    ]

    operations = [
        migrations.RunPython(seed_specialties_from_users, migrations.RunPython.noop),
    ]

