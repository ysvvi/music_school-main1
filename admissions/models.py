from django.db import models


class Department(models.Model):
    name = models.CharField('Отделение', max_length=200, unique=True)
    slug = models.SlugField('Slug', max_length=200, unique=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Отделение'
        verbose_name_plural = 'Отделения'
        ordering = ('order', 'name')

    def __str__(self):
        return self.name


class Direction(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='directions',
        verbose_name='Отделение',
    )
    name = models.CharField('Направление', max_length=200)
    slug = models.SlugField('Slug', max_length=200)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    description = models.TextField('Описание', blank=True)
    duration = models.CharField('Срок обучения', max_length=200, blank=True)
    curriculum = models.TextField('Учебный план', blank=True)

    class Meta:
        verbose_name = 'Направление'
        verbose_name_plural = 'Направления'
        ordering = ('order', 'name')
        constraints = [
            models.UniqueConstraint(fields=['department', 'slug'], name='uniq_direction_slug_in_department'),
            models.UniqueConstraint(fields=['department', 'name'], name='uniq_direction_name_in_department'),
        ]

    def __str__(self):
        return f'{self.department.name}: {self.name}'
