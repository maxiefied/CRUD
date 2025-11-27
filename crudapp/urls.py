from django.urls import path, include
from crudapp import views
from crudapp.views import *

urlpatterns = [
    path('', views.user_list),
    path('Add/', views.AddUser),
    path('Edit/<id>', views.EditUser),
    path('Delete/<id>', views.DeleteUser),
    path('View/<id>', views.ViewUser),
]