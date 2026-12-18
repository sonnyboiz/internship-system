from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest

User = get_user_model()


# Challenge A: nested student output (username, email, role)
class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['username', 'email', 'role']

    def get_role(self, obj):
        if obj.is_superuser:
            return 'Admin'
        group = obj.groups.first()
        return group.name if group else 'No role assigned'


class InternshipRequestSerializer(serializers.ModelSerializer):
    student_username = serializers.ReadOnlyField(source='student.username')
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            'id', 'student', 'student_username', 'company_name', 'position',
            'start_date', 'end_date', 'status', 'created_at',
        ]
        # 'student' is read-only because the view assigns it from request.user
        # (serializer.save(student=request.user)).
        read_only_fields = ['id', 'student', 'status', 'created_at']

    # Challenge C: start_date must be strictly earlier than end_date
    def validate(self, attrs):
        start = attrs.get('start_date', getattr(self.instance, 'start_date', None))
        end = attrs.get('end_date', getattr(self.instance, 'end_date', None))
        if start and end and start >= end:
            raise serializers.ValidationError(
                {'end_date': 'End date must be later than start date.'}
            )
        return attrs
