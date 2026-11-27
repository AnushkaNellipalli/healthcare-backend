from rest_framework import serializers

from doctors.serializers import DoctorSerializer
from .models import PatientDoctorMapping


class MappingSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source="patient.name", read_only=True)
    doctor_name = serializers.CharField(source="doctor.name", read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "patient", "doctor", "patient_name", "doctor_name", "assigned_at")
        read_only_fields = ("id", "assigned_at")

    def validate_patient(self, patient):
        # A user may only assign doctors to their own patients
        if patient.created_by_id != self.context["request"].user.id:
            raise serializers.ValidationError("Patient not found.")
        return patient

    def validate(self, attrs):
        if PatientDoctorMapping.objects.filter(patient=attrs["patient"], doctor=attrs["doctor"]).exists():
            raise serializers.ValidationError("This doctor is already assigned to this patient.")
        return attrs


class AssignedDoctorSerializer(serializers.ModelSerializer):
    """Doctor details + mapping id (needed for DELETE /api/mappings/<id>/)."""
    doctor = DoctorSerializer(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "doctor", "assigned_at")
