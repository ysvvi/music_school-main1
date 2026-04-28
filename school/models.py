from django.db import models

class Subject(models.Model):
    name = models.CharField('Предмет', max_length=200, unique=True)

    class Meta:
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предметы'

    def __str__(self):
        return self.name


class Teacher(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    photo = models.FileField('Фото', upload_to='teachers/', blank=True, null=True)
    subjects = models.ManyToManyField(Subject, verbose_name='Предметы', blank=True, related_name='teachers')
    work_experience_years = models.PositiveSmallIntegerField('Стаж (лет)', default=0)
    bio = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподавательский состав'

    def __str__(self):
        return self.full_name


class AttestationDocument(models.Model):
    title = models.CharField('Название', max_length=200, default='Аттестация')
    file = models.FileField('PDF файл', upload_to='attestation/')
    uploaded_at = models.DateTimeField('Загружено', auto_now_add=True)

    class Meta:
        verbose_name = 'Аттестация (PDF)'
        verbose_name_plural = 'Аттестация (PDF)'

    def __str__(self):
        return self.title
