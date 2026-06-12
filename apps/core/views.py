from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from apps.predictions.models import PredictionHistory
from django.shortcuts import render, redirect, get_object_or_404

import json

def home(request):
    recent_predictions = PredictionHistory.objects.order_by("-id")[:50]

    total_predictions = PredictionHistory.objects.count()

    surge_count = PredictionHistory.objects.filter(
        traffic_status="Surge"
    ).count()

    average_price = (
        sum(float(x.estimated_price) for x in PredictionHistory.objects.all())
        / total_predictions
        if total_predictions > 0
        else 0
    )

    chart_prices = [
        float(x.estimated_price)
        for x in reversed(recent_predictions)
    ]

    chart_labels = [
        f"Trip {i+1}"
        for i in range(len(chart_prices))
    ]

    return render(
        request,
        "core/home.html",
        {
            "recent_predictions": recent_predictions,
            "total_predictions": total_predictions,
            "surge_count": surge_count,
            "average_price": round(average_price, 2),
            "chart_prices": json.dumps(chart_prices),
            "chart_labels": json.dumps(chart_labels),
        },
    )

def delete_prediction(request, prediction_id):
    prediction = get_object_or_404(
        PredictionHistory,
        id=prediction_id
    )

    prediction.delete()

    return redirect("home")

@api_view(["GET"])
def health_check(request):
    return Response(
        {
            "status": "ok",
            "service": "SmartCommute"
        }
    )