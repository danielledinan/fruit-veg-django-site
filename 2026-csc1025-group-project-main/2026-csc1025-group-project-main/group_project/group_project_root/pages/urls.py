from django.urls import path
from . import views

urlpatterns = [
    path('references/', views.references, name='references'),
    path('<str:c1>/<str:c2>/<str:c3>/', views.treasure, name='treasure'),
    path('about/', views.about, name='about'),
    path('further_info/', views.further_info, name='further_info'),
    path('<str:pagename>/', views.index, name='index'),
    path('', views.index, name='index'),
]