from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Student
        fields=[
            'id','first_name','last_name','email','age',
            'is_active','created_at','updated_at','full_name',
        ]

        read_only_fields=['created_at','updated_at']

    def get_full_name(self,obj):
        return obj.first_name+" "+obj.last_name

    def validate_age(self,value):
        if value < 5:
            raise serializers.ValidationError("Age must be at least 5")
        return value

    def validate(self,attrs):
        if attrs.get('first_name') and attrs.get('last_name'):
            if attrs.get('first_name').strip().lower() == attrs.get('last_name').strip().lower():
                raise serializers.ValidationError("Student name cannot be the same as its surname")

        return attrs
