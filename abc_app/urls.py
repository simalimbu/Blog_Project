from django.urls import path
from .views.main_view import index1

urlpatterns = [
    path('index/',index1,name="index")
]

