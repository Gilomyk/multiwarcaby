from django.http import JsonResponse
from django.urls import path

# test method
def ping(request):
    return JsonResponse({"message": "To jest projekt gry multiwarcaby"})

urlpatterns = [
    path("ping", ping)
]
