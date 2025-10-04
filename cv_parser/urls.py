from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                    # homepage
    path('upload/', views.upload_cv, name='upload_cv'),   # upload page
    path('result/<int:pk>/', views.result, name='result'),
    path('categories/', views.categories, name='categories'),
]
