from django.shortcuts import render

def internal_rules(request):
    return render(request, 'pages/internal_rules.html')


def about_school(request):
    return render(request, 'pages/about_school.html')


def contacts(request):
    return render(request, 'pages/contacts.html')
