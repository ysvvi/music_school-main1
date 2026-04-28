from django.db import models


class Weekday(models.TextChoices):
    MON = "mon", "Понедельник"
    TUE = "tue", "Вторник"
    WED = "wed", "Среда"
    THU = "thu", "Четверг"
    FRI = "fri", "Пятница"
    SAT = "sat", "Суббота"
    SUN = "sun", "Воскресенье"


class Specialty(models.Model):
    name = models.CharField("Специальность", max_length=200, unique=True)

    class Meta:
        verbose_name = "Специальность"
        verbose_name_plural = "Специальности"
        ordering = ("name",)

    def __str__(self):
        return self.name


class ClassGroup(models.Model):
    name = models.CharField("Класс", max_length=100, unique=True)

    class Meta:
        verbose_name = "Класс"
        verbose_name_plural = "Классы"
        ordering = ("name",)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    full_name = models.CharField("ФИО преподавателя", max_length=200, unique=True)

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели (расписание)"
        ordering = ("full_name",)

    def __str__(self):
        return self.full_name


class StudentLesson(models.Model):
    specialty = models.ForeignKey(Specialty, on_delete=models.CASCADE, related_name="student_lessons", verbose_name="Специальность")
    class_group = models.ForeignKey(ClassGroup, on_delete=models.CASCADE, related_name="student_lessons", verbose_name="Класс")
    subject = models.ForeignKey("school.Subject", on_delete=models.PROTECT, related_name="student_lessons", verbose_name="Предмет", blank=True, null=True)
    weekday = models.CharField("День недели", max_length=3, choices=Weekday.choices)
    start_time = models.TimeField("Начало")
    end_time = models.TimeField("Окончание")
    teacher = models.ForeignKey(Teacher, on_delete=models.PROTECT, related_name="student_lessons", verbose_name="Преподаватель")
    room = models.CharField("Кабинет", max_length=50)

    class Meta:
        verbose_name = "Занятие (ученики)"
        verbose_name_plural = "Расписание (ученики)"
        ordering = ("weekday", "start_time")

    def __str__(self):
        return f"{self.class_group} {self.get_weekday_display()} {self.start_time}-{self.end_time}"


class TeacherLevel(models.TextChoices):
    BEGINNER = "beginner", "Начальный"
    MIDDLE = "middle", "Средний"
    ADVANCED = "advanced", "Продвинутый"


class TeacherLesson(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="teacher_lessons", verbose_name="Преподаватель")
    specialty = models.ForeignKey(Specialty, on_delete=models.CASCADE, related_name="teacher_lessons", verbose_name="Специальность", blank=True, null=True)
    class_group = models.ForeignKey(ClassGroup, on_delete=models.CASCADE, related_name="teacher_lessons", verbose_name="Класс", blank=True, null=True)
    subject = models.ForeignKey("school.Subject", on_delete=models.PROTECT, related_name="teacher_lessons", verbose_name="Предмет", blank=True, null=True)
    weekday = models.CharField("День недели", max_length=3, choices=Weekday.choices)
    start_time = models.TimeField("Начало")
    end_time = models.TimeField("Окончание")
    class_level = models.CharField("Класс", max_length=20, choices=TeacherLevel.choices, blank=True)
    room = models.CharField("Кабинет", max_length=50)

    class Meta:
        verbose_name = "Занятие (преподаватели)"
        verbose_name_plural = "Расписание (преподаватели)"
        ordering = ("weekday", "start_time")

    def __str__(self):
        return f"{self.teacher} {self.get_weekday_display()} {self.start_time}-{self.end_time}"
