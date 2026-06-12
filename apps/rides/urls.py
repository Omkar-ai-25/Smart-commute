from django.urls import path

from apps.rides.views import RideSearchListCreateView


urlpatterns = [
    path("", RideSearchListCreateView.as_view(), name="ride-search-list-create"),
]

