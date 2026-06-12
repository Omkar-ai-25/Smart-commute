from rest_framework import serializers

from apps.rides.models import RideSearch


class RideSearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = RideSearch
        fields = "__all__"
        read_only_fields = ("id", "created_at")

