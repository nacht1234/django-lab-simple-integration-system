from django.urls import path
from .views import StudentSummaryView

urlpatterns = [
    path('summary/<str:student_id>/', StudentSummaryView.as_view()),
]
