from rest_framework import serializers

from .models import Doctor
from .models import DoctorAvailability


class DoctorSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()

    class Meta:
        model = Doctor
        fields = "__all__"

    def get_name(self, obj):
        return obj.user.get_full_name() or obj.user.username


class DoctorAvailabilitySerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorAvailability

        fields = "__all__"