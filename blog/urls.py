from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('topic/<int:topic_id>/', views.topic_detail, name='topic_detail'),
    path('search/', views.topic_search, name='topic_search'),
]
