from django.urls import path
from intranet.views import *

urlpatterns = [
    path('', home, name='home'),
]
