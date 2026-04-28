from django.db import models

class Event(models.Model):
    title = models.CharField("Название", max_length=255)
    description = models.TextField("Описание", blank=True)
    image = models.ImageField("Изображение", upload_to="events/", blank=True, null=True)
    starts_at = models.DateTimeField("Дата и время")
    location = models.CharField("Место", max_length=255, blank=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "Событие"
        verbose_name_plural = "События"
        ordering = ["starts_at"]

    def __str__(self) -> str:
        return self.title
