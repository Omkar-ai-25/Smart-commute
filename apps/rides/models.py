from django.db import models


class RideSearch(models.Model):
    source = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    cab_type = models.CharField(max_length=40)
    ride_name = models.CharField(max_length=80)
    distance = models.FloatField()
    hour = models.PositiveSmallIntegerField()
    day = models.PositiveSmallIntegerField()
    month = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.cab_type} {self.ride_name}: {self.source} to {self.destination}"

