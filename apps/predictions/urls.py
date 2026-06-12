from django.urls import path

from apps.predictions.views import prediction_view


urlpatterns = [
    path("", prediction_view, name="prediction"),
    path("predict/", prediction_view, name="predict"),
]
