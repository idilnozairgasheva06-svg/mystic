from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_friends, name='all_friends'),
    path('create/', views.create, name='create_friend'),
    path('update/<int:pk>', views.update, name='update_friend'),
    path('delete/<int:pk>', views.delete, name='delete_friend')  
]
