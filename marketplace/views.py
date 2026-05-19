from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

from jobs.models import Job
from .models import Application
from .services import deduct_connects
from django.http import HttpResponse


@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    # prevent duplicate applications
    if Application.objects.filter(job=job, freelancer=request.user).exists():
        return JsonResponse({"error": "Already applied"}, status=400)

    try:
        cost = deduct_connects(request.user, job)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

    Application.objects.create(
        job=job,
        freelancer=request.user,
        cover_letter="Applied via Habesha Sra"
    )

    return JsonResponse({
        "message": "Application successful",
        "connects_used": cost,
        "remaining_connects": request.user.sra_connects
    })

def apply_job(request, job_id):
    return HttpResponse(f"Applying to job {job_id}")
def marketplace_home(request):
    return HttpResponse("Marketplace Home Page 🚀")