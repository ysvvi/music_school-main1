from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Ученик/Родитель'),
        ('teacher', 'Преподаватель'),
        ('admin', 'Администратор'),
    )
    role = models.CharField('Роль', max_length=10, choices=ROLE_CHOICES, default='student')
    phone = models.CharField('Телефон', max_length=20, blank=True, null=True)

    def __str__(self):
        display_name = " ".join(part for part in [self.last_name, self.first_name] if part).strip()
        return display_name or self.username


class AllowedStudent(models.Model):
    full_name = models.CharField('ФИО ученика', max_length=200, unique=True)
    specialty = models.CharField('Специальность', max_length=200, blank=True)
    class_name = models.CharField('Класс', max_length=100, blank=True)

    class Meta:
        verbose_name = 'Ученик (для регистрации)'
        verbose_name_plural = 'Ученики (для регистрации)'

    def __str__(self):
        return self.full_name


class AllowedTeacher(models.Model):
    full_name = models.CharField('ФИО преподавателя', max_length=200, unique=True)
    specialty = models.CharField('Специальность', max_length=200, blank=True)

    class Meta:
        verbose_name = 'Преподаватель (для регистрации)'
        verbose_name_plural = 'Преподаватели (для регистрации)'

    def __str__(self):
        return self.full_name


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    specialty = models.CharField('Специальность', max_length=200, blank=True)
    class_name = models.CharField('Класс', max_length=100, blank=True)
    parent_phone = models.CharField('Телефон родителя', max_length=20, blank=True)

    class Meta:
        verbose_name = 'Профиль ученика'
        verbose_name_plural = 'Профили учеников'

    def __str__(self):
        return self.user.username


class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    specialty = models.CharField('Специальность', max_length=200, blank=True)
    phone = models.CharField('Телефон', max_length=20, blank=True)

    class Meta:
        verbose_name = 'Профиль преподавателя'
        verbose_name_plural = 'Профили преподавателей'

    def __str__(self):
        return self.user.username
