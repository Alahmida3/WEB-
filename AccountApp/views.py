from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from .models import Doctor

# Create your views here.
def index(request):
    return HttpResponse ("you are looking to the index ")

def affiche (request):
    context = {'classe': "3A33"}
    return render (request , 'affiche.html', context)

def bonjour (request, classe):
    return HttpResponse(f"Bonjour {classe}")


def ListMedecin(request):
    medecins = Doctor.objects.prefetch_related("specialties").order_by("username")
    context = {"medecins": medecins}
    return render(request, "list_medecin.html", context)


def DetailMedecin(request, pk):
    medecin = get_object_or_404(
        Doctor.objects.prefetch_related("specialties", "appointments__patient"),
        pk=pk,
    )
    rendez_vous = medecin.appointments.all()
    patients = {rdv.patient for rdv in rendez_vous if getattr(rdv, "patient", None)}

    context = {
        "medecin": medecin,
        "specialties": medecin.specialties.all(),
        "rendez_vous": rendez_vous,
        "patients": patients,
    }
    return render(request, "detail_medecin.html", context)
