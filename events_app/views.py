from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Event, Registration
from .permissions import IsOrganizerOrReadOnly
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOrganizerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def register(self, request, pk=None):
        event = self.get_object()
        user = request.user

        if Registration.objects.filter(user=user, event=event).exists():
            return Response(
                {'detail': 'Ви вже зареєстровані на цю подію.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        Registration.objects.create(user=user, event=event)
        return Response(
            {'detail': 'Успішно зареєстровано!'},
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=['delete'], permission_classes=[permissions.IsAuthenticated])
    def unregister(self, request, pk=None):
        event = self.get_object()
        user = request.user

        registration = Registration.objects.filter(user=user, event=event).first()

        if not registration:
            return Response(
                {'detail': 'Ви не були зареєстровані на цю подію.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        registration.delete()
        return Response(
            {'detail': 'Реєстрацію скасовано.'},
            status=status.HTTP_204_NO_CONTENT
        )