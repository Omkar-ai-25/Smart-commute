import logging

from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response

from apps.predictions.serializers import PredictionRequestSerializer
from apps.predictions.services import create_prediction
from ml.predict import ModelArtifactNotFound


logger = logging.getLogger(__name__)


@api_view(["POST"])
def prediction_view(request):
    serializer = PredictionRequestSerializer(data=request.data)
    if not serializer.is_valid():
        logger.warning("Prediction validation failed", extra={"errors": serializer.errors})
        return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    try:
        return Response(create_prediction(serializer.validated_data), status=status.HTTP_200_OK)
    except ModelArtifactNotFound as exc:
        return Response({"error": str(exc)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
    except Exception:
        return Response({"error": "Prediction failed."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
