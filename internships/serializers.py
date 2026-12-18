from rest_framework import serializers
from .models import InternshipRequest


class InternshipRequestSerializer(serializers.ModelSerializer):
    student_username = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = InternshipRequest
        fields = [
            'id', 'student', 'student_username', 'company_name', 'position',
            'start_date', 'end_date', 'status', 'created_at',
        ]
        # 'student' is read-only because the view assigns it from request.user
        # (serializer.save(student=request.user)). If it were writable, every
        # POST without a "student" field would fail with HTTP 400.
        read_only_fields = ['id', 'student', 'status', 'created_at']
