from django.db import models

class NewsItem(models.Model):
    title = models.CharField("Заголовок", max_length=255)
    summary = models.TextField("Кратко", blank=True)
    body = models.TextField("Текст", blank=True)
    image = models.ImageField("Изображение", upload_to="news/", blank=True, null=True)
    published_at = models.DateTimeField("Дата публикации", blank=True, null=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
        ordering = ["-published_at", "-created_at"]

    def __str__(self) -> str:
        return self.title
