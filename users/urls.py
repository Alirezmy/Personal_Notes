from django.urls import path
from users.views import UserLoginView, UserRegisterView

urlpatterns = [
    path('login/', UserLoginView.as_view()),
    path('register/', UserRegisterView.as_view()),
]
