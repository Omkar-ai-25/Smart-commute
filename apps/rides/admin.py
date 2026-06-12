from django.contrib import admin

from apps.rides.models import RideSearch


@admin.register(RideSearch)
class RideSearchAdmin(admin.ModelAdmin):
    list_display = ("source", "destination", "cab_type", "ride_name", "distance", "created_at")
    list_filter = ("cab_type", "ride_name", "source", "destination")
    search_fields = ("source", "destination", "cab_type", "ride_name")

