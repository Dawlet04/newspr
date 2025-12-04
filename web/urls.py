from django.urls import path
from .views import registration,homepage
urlpatterns = [
                    path('',homepage,name='home'),
                    path('reg/',registration,name='regis')

]