from django.urls import path
from apps.core.views import (
    home,
    health_check,
    delete_prediction
)

urlpatterns = [
    path("", home, name="home"),
    path("health/", health_check, name="health-check"),

    path(
        "delete/<int:prediction_id>/",
        delete_prediction,
        name="delete_prediction"
    ),
]