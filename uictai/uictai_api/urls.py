from django.urls import path
from .views import RegisterView, LoginView, ChatView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("chat/", ChatView.as_view()),  # Chat endpoint
]