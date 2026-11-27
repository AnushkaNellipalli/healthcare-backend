from rest_framework import serializers

from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ("id", "name", "age", "gender", "phone", "address", "medical_history", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_age(self, value):
        if not 0 <= value <= 150:
            raise serializers.ValidationError("Age must be between 0 and 150.")
        return value

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Name cannot be blank.")
        return value.strip()

    def validate_phone(self, value):
        if value and not value.lstrip("+").isdigit():
            raise serializers.ValidationError("Phone must contain only digits (optionally starting with +).")
        return value
