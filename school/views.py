from pathlib import Path

from django.http import FileResponse, Http404
from django.shortcuts import render

from .models import AttestationDocument, Teacher


def teacher_list(request):
    teachers = Teacher.objects.prefetch_related('subjects').all().order_by('full_name')
    return render(request, 'school/teacher_list.html', {'teachers': teachers})


def attestation(request):
    document = AttestationDocument.objects.order_by('-uploaded_at').first()
    return render(request, 'school/attestation.html', {'document': document})


def attestation_file(request):
    document = AttestationDocument.objects.order_by('-uploaded_at').first()
    if not document or not document.file:
        raise Http404

    filename = Path(document.file.name).name
    response = FileResponse(document.file.open('rb'), content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="{filename}"'
    return response
