from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from Courses import views

r = DefaultRouter()
r.register('categories', views.CategoryViewSet)
r.register('comments', views.CommentViewSet)
r.register('courses', views.CourseViewSet)
urlpatterns = [
    path('', include(r.urls)),
]
