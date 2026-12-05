from django.db.models import Model
from django.http import HttpResponse
from django.shortcuts import render
from pip._internal import self_outdated_check

from rest_framework import viewsets, generics, filters


from Courses import serializers, paginators
from Courses.models import Category, Comment, Course
from Courses.serializers import CategorySerializer
from rest_framework.decorators import action
from rest_framework.response import Response


def index(request):
    return HttpResponse('Hi')


class CategoryViewSet(viewsets.ViewSet, generics.ListAPIView):
        queryset = Category.objects.filter(active=True)
        serializer_class = serializers.CategorySerializer


class CommentViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Comment.objects.filter(active=True)
    serializer_class = serializers.CommetSerializer


class CourseViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Course.objects.filter(active=True)
    serializer_class = serializers.CourseSerializer
    pagination_class = paginators.CoursePaginator
    filter_backends = [filters.SearchFilter]
    search_fields = ['subject','=category__id']

    def get_queryset(self):
        query = self.queryset
        q = self.request.query_params.get('q')
        if q:
            query = query.filter(subject__icontains=q)

        category_id = self.request.query_params.get('category_id')
        if category_id:
            query = query.filter(category_id=category_id)

        return query

    @action(methods=['get'], url_path='lessons', detail=True)
    def get_lessons(self, request, pk):
        lessons = self.get_object().lesson_set.filter(active=True)

        return Response(serializers.LessonSerializer(lessons, many=True).data)
