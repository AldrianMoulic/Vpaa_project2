from django.db import models
from django.utils import timezone
from django.core.files.base import ContentFile
import io
from PIL import Image, ImageDraw, ImageFont
import os


class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    start = models.DateTimeField()
    end = models.DateTimeField()

    def __str__(self):
        return self.title


class Attendee(models.Model):
    
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return self.full_name


class Attendance(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='attendances')
    attendee = models.ForeignKey(Attendee, on_delete=models.CASCADE, related_name='attendances')
    timestamp = models.DateTimeField(default=timezone.now)
    present = models.BooleanField(default=False)
    certificate = models.FileField(upload_to='certificates/', null=True, blank=True)

    class Meta:
        unique_together = ('event', 'attendee')

    def __str__(self):
        return f"{self.attendee} - {self.event} - {'Present' if self.present else 'Absent'}"


class Survey(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='surveys')
    title = models.CharField(max_length=255)
    
    questions = models.JSONField(default=list)

    def __str__(self):
        return f"{self.title} ({self.event})"


class SurveyResponse(models.Model):
    attendance = models.ForeignKey(Attendance, on_delete=models.CASCADE, related_name='survey_responses')
    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name='responses')
    answers = models.JSONField(default=dict)  # {question_id: answer}
    submitted_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('attendance', 'survey')

    def __str__(self):
        return f"Response by {self.attendance.attendee} for {self.survey}"