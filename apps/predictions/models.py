from django.db import models


class PredictionHistory(models.Model):
    source = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    cab_type = models.CharField(max_length=40)
    distance = models.FloatField()
    hour = models.PositiveSmallIntegerField()
    temperature = models.FloatField()
    request_payload = models.JSONField()
    estimated_price = models.FloatField(null=True, blank=True)
    traffic_status = models.CharField(max_length=20, blank=True)
    response_payload = models.JSONField(null=True, blank=True)
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"]),
            models.Index(fields=["source", "destination"]),
            models.Index(fields=["traffic_status"]),
        ]

    def __str__(self) -> str:
        return f"{self.source} to {self.destination} at {self.created_at:%Y-%m-%d %H:%M:%S}"

