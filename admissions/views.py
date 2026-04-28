from django.shortcuts import get_object_or_404, render

from .models import Department


def admissions_home(request):
    departments = Department.objects.prefetch_related('directions').all()
    return render(request, 'admissions/admissions_home.html', {'departments': departments})


def department_detail(request, department_slug):
    department = get_object_or_404(
        Department.objects.prefetch_related('directions'),
        slug=department_slug,
    )
    directions = list(department.directions.all())
    return render(
        request,
        'admissions/department_detail.html',
        {'department': department, 'directions': directions},
    )
