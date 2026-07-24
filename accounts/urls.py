# accounts/urls.py  (new file)
from django.urls import path
from . import views
 
urlpatterns = [ 
    path('', views.login_page),
    path('login/', views.login_view),
     path('api/parts/', views.search_parts),
]
