from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Event, Attendee, Attendance, Survey, SurveyResponse
from .serializers import EventSerializer, AttendeeSerializer, AttendanceSerializer, SurveySerializer, SurveyResponseSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('attendee', 'event').all()
    serializer_class = AttendanceSerializer

    @action(detail=True, methods=['post'])
    def mark_present(self, request, pk=None):
        attendance = self.get_object()
        attendance.present = True
        attendance.save()
        serializer = self.get_serializer(attendance)
        return Response(serializer.data)


class SurveyViewSet(viewsets.ModelViewSet):
    queryset = Survey.objects.all()
    serializer_class = SurveySerializer


class SurveyResponseViewSet(viewsets.ModelViewSet):
    queryset = SurveyResponse.objects.select_related('attendance', 'survey').all()
    serializer_class = SurveyResponseSerializer



from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, AttendanceViewSet, SurveyViewSet, SurveyResponseViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'attendances', AttendanceViewSet)
router.register(r'surveys', SurveyViewSet)
router.register(r'survey-responses', SurveyResponseViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]