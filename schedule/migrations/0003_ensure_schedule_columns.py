from django.db import migrations


def _get_columns(schema_editor, table_name: str) -> set[str]:
    with schema_editor.connection.cursor() as cursor:
        cursor.execute(f"PRAGMA table_info({table_name})")
        return {row[1] for row in cursor.fetchall()}


def _add_column_if_missing(schema_editor, table_name: str, column_name: str, sql_type: str) -> None:
    columns = _get_columns(schema_editor, table_name)
    if column_name in columns:
        return
    schema_editor.execute(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {sql_type} NULL")


def ensure_schedule_columns(apps, schema_editor):
    if schema_editor.connection.vendor != "sqlite":
        return

    existing_tables = set(schema_editor.connection.introspection.table_names())

    if "schedule_studentlesson" in existing_tables:
        _add_column_if_missing(schema_editor, "schedule_studentlesson", "subject_id", "bigint")

    if "schedule_teacherlesson" in existing_tables:
        _add_column_if_missing(schema_editor, "schedule_teacherlesson", "specialty_id", "bigint")
        _add_column_if_missing(schema_editor, "schedule_teacherlesson", "class_group_id", "bigint")
        _add_column_if_missing(schema_editor, "schedule_teacherlesson", "subject_id", "bigint")


class Migration(migrations.Migration):
    dependencies = [
        ("schedule", "0002_studentlesson_subject_teacherlesson_class_group_and_more"),
    ]

    operations = [
        migrations.RunPython(ensure_schedule_columns, migrations.RunPython.noop),
    ]
