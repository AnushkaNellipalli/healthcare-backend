from rest_framework import serializers

from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ("id", "name", "specialization", "email", "phone", "experience_years", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Name cannot be blank.")
        return value.strip()

    def validate_experience_years(self, value):
        if value > 70:
            raise serializers.ValidationError("Experience years looks invalid.")
        return value

    def validate_phone(self, value):
        if value and not value.lstrip("+").isdigit():
            raise serializers.ValidationError("Phone must contain only digits (optionally starting with +).")
        return value
