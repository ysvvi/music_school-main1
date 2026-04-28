from django.shortcuts import get_object_or_404, render

from .models import NewsItem


def news_list(request):
    news = NewsItem.objects.all()
    return render(request, "news/news_list.html", {"news": news})


def news_detail(request, pk: int):
    item = get_object_or_404(NewsItem, pk=pk)
    return render(request, "news/news_detail.html", {"item": item})
