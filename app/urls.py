from django.urls import path
from .views import *

urlpatterns = [
    path("register/", RegisterAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("refresh/", RefreshAPIView.as_view()),
    path("profile/", ProfileAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
]