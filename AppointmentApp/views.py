from django.shortcuts import get_object_or_404, render
from django.utils.text import slugify
from .models import Appointment


def liste_rendez_vous_par_statut(request, status):
    # On lit les choices du modèle : ex. ("PENDING", "En attente")
    # slugify("En attente") -> "en-attente", slugify("Confirmé") -> "confirme"
    choices = Appointment._meta.get_field("status").choices
    valeurs = [
        value
        for value, label in choices
        if slugify(str(value)) == status or slugify(str(label)) == status
    ]

    # Si le champ n'a pas de choices, on essaie directement la valeur de l'URL
    if not valeurs:
        valeurs = [status, status.replace("-", " "), status.replace("-", "_")]

    rendez_vous = (
        Appointment.objects.filter(status__in=valeurs)
        .select_related("patient", "doctor")
        .order_by("-appointment_date")
    )

    context = {
        "status": status,
        "rendez_vous": rendez_vous,
    }
    return render(request, "liste_statut.html", context)


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(
        Appointment.objects.select_related("patient", "doctor"),
        pk=rdv_id,
        patient_id=patient_id,
    )
    return render(request, "detail_rdv.html", {"rdv": rdv})