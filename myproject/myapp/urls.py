from django.urls import path
from .views import StudentAPI

urlpatterns = [
    path("get-data/",StudentAPI.as_view(), name='get-data')
]