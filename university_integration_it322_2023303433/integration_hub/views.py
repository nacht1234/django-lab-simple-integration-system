import requests
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.
class StudentSummaryView(APIView):
    def get(self, request, student_id):
        student_api = f"http://127.0.0.1:8000/api/v1/students/?student_id={student_id}"
        library_api = f"http://127.0.0.1:8000/api/v1/library/?student_id={student_id}"
        payment_api = f"http://127.0.0.1:8000/api/v1/payments/?student_id={student_id}"

        student_data = requests.get(student_api).json()
        library_data = requests.get(library_api).json()
        payment_data = requests.get(payment_api).json()

        result = {
            "student": student_data,
            "library": library_data,
            "payment": payment_data,
        }

        return Response(result)