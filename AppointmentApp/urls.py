from django.urls import path, re_path
from . import views

app_name = "appointment"

urlpatterns = [
    re_path(
        r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
        views.liste_rendez_vous_par_statut,
        name="liste_par_statut",
    ),
    path("<int:patient_id>/<int:rdv_id>/", views.DetailRdv, name="detail_rdv"),
]