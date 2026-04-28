from django.db import models


class CallRequest(models.Model):
    phone = models.CharField(max_length=32)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Заявка на звонок"
        verbose_name_plural = "Заявки на звонок"

    def __str__(self) -> str:
        return f"{self.phone} ({self.created_at:%Y-%m-%d %H:%M})"


class TrialLessonRequest(models.Model):
    AGE_UNDER7 = "under7"
    AGE_7_10 = "7-10"
    AGE_11_14 = "11-14"
    AGE_OVER14 = "over14"

    AGE_CHOICES = [
        (AGE_UNDER7, "до 7 лет"),
        (AGE_7_10, "7-10 лет"),
        (AGE_11_14, "11-14 лет"),
        (AGE_OVER14, "старше 14 лет"),
    ]

    parent_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=32)
    child_age = models.CharField(max_length=16, choices=AGE_CHOICES)
    extra_info = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Заявка на пробное занятие"
        verbose_name_plural = "Заявки на пробное занятие"

    def __str__(self) -> str:
        return f"{self.parent_name} ({self.phone})"
