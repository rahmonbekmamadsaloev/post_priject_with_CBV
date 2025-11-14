from django.urls import path , include
from .views import *

urlpatterns = [
    path ('auth',PostView.as_view()),
    path('<int:pk>/', PutView.as_view()),
     path('patch<int:pk>/', PatchView.as_view())

]
