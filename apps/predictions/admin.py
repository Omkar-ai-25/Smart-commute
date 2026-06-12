from django.contrib import admin

from apps.predictions.models import PredictionHistory


@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display = ("source", "destination", "cab_type", "distance", "estimated_price", "traffic_status", "created_at")
    list_filter = ("cab_type", "traffic_status", "source", "destination")
    search_fields = ("source", "destination", "cab_type")
    readonly_fields = ("request_payload", "response_payload", "error_message", "created_at")

