from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# GET list of requests & POST new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    # Anyone can read; creating requires login (student is taken from
    # request.user, which would crash for an anonymous user).
    permission_classes = [IsAuthenticatedOrReadOnly]

    # Challenge B: filter by status, e.g. /api/v1/internships/?status=APPROVED
    def get_queryset(self):
        queryset = InternshipRequest.objects.all()
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status.upper())
        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# GET detail, PUT full update, PATCH partial update, DELETE item
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
