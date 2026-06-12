from django.contrib import admin
from django.urls import include, path

from apps.predictions.views import prediction_view


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("api/predict/", prediction_view, name="predict"),
    path("api/rides/", include("apps.rides.urls")),
    path("api/predictions/", include("apps.predictions.urls")),
]
