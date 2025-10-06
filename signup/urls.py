from django.urls import path
from signup.views import signup_view, signup_success

urlpatterns = [
    path('', signup_view, name='signup'),
    path('success/', signup_success, name='signup_success'),
]
