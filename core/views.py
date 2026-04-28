from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from events.models import Event
from news.models import NewsItem
from .models import CallRequest, TrialLessonRequest

def index(request):
    upcoming_events = Event.objects.filter(starts_at__gte=timezone.now()).order_by("starts_at")[:3]
    latest_news = NewsItem.objects.order_by("-published_at", "-created_at")[:5]
    return render(request, "core/index.html", {"upcoming_events": upcoming_events, "latest_news": latest_news})


@require_POST
def call_request(request):
    phone = (request.POST.get("phone") or "").strip()
    if not phone:
        messages.error(request, "Введите номер телефона.")
        return redirect(request.META.get("HTTP_REFERER", "index"))

    CallRequest.objects.create(phone=phone)
    messages.success(request, "Ваша заявка отправлена. Мы свяжемся с вами в ближайшее время!")
    return redirect(request.META.get("HTTP_REFERER", "index"))


@require_POST
def trial_request(request):
    parent_name = (request.POST.get("parent_name") or "").strip()
    phone = (request.POST.get("phone") or "").strip()
    child_age = (request.POST.get("child_age") or "").strip()
    extra_info = (request.POST.get("extra_info") or "").strip()

    allowed_ages = {choice[0] for choice in TrialLessonRequest.AGE_CHOICES}
    if not parent_name or not phone or child_age not in allowed_ages:
        messages.error(request, "Заполните обязательные поля.")
        return redirect(request.META.get("HTTP_REFERER", "index"))

    TrialLessonRequest.objects.create(
        parent_name=parent_name,
        phone=phone,
        child_age=child_age,
        extra_info=extra_info,
    )
    messages.success(request, "Заявка на пробное занятие отправлена. Мы свяжемся с вами в ближайшее время!")
    return redirect(request.META.get("HTTP_REFERER", "index"))
