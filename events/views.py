from django.shortcuts import render

from django.utils import timezone

from .models import Event


def events_list(request):
    events = Event.objects.filter(starts_at__gte=timezone.now()).order_by("starts_at")
    past_events = Event.objects.filter(starts_at__lt=timezone.now()).order_by("-starts_at")[:10]
    return render(request, "events/events_list.html", {"events": events, "past_events": past_events})
