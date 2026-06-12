from rest_framework import serializers


class PredictionRequestSerializer(serializers.Serializer):
    distance = serializers.FloatField(min_value=0.01, max_value=100.0)
    hour = serializers.IntegerField(min_value=0, max_value=23)
    temperature = serializers.FloatField(min_value=-100.0, max_value=150.0)
    source = serializers.CharField(max_length=120, allow_blank=False, trim_whitespace=True)
    destination = serializers.CharField(max_length=120, allow_blank=False, trim_whitespace=True)
    cab_type = serializers.ChoiceField(choices=["Lyft", "Uber"])

    def validate(self, attrs):
        if attrs["source"].casefold() == attrs["destination"].casefold():
            raise serializers.ValidationError({"destination": "Destination must be different from source."})
        return attrs

