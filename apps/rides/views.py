from rest_framework.generics import ListCreateAPIView

from apps.rides.models import RideSearch
from apps.rides.serializers import RideSearchSerializer


class RideSearchListCreateView(ListCreateAPIView):
    queryset = RideSearch.objects.all()
    serializer_class = RideSearchSerializer

