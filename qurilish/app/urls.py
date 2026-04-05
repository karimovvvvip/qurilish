from django.urls import path
from .views import *

urlpatterns = [
    path('', home),
    path('company/<int:id>/', company_page),
    path('building/<int:id>/', building_page),
]