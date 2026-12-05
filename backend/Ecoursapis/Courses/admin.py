from itertools import count

from django.contrib import admin
from django.db.models.aggregates import Count
from django.template.response import TemplateResponse
from django.urls import path
from django.utils.safestring import mark_safe
from Courses.models import Category, Course, Lesson, Tag

#Xử lý ô nhập liệu của admin có thể xử lý văn bản như word
#class LessonForm():


class LessonAdmin(admin.ModelAdmin):
    list_display = ['id','subject','active','create_date','update_date']
    # hien thi anh khi upload
    readonly_fields = ["img_view"]

    def img_view(self,lesson):
        return mark_safe(f'<img src="/static/{lesson.image.name}" width=200> ')


class MyAdminSite(admin.AdminSite):
    site_header = 'Triu_EcoursApp'

    def get_urls(self):
        return [
            path('stats/', self.stats_view)
        ] + super().get_urls()

    def stats_view(self, request):
        category_stats_course = Category.objects.annotate(total_courses = Count('course__id')).values('id','name','total_courses')
        course_stats_lesson = Course.objects.annotate(total_lesson=Count('lesson__id')).values('id', 'subject', 'description', 'total_lesson')
        return TemplateResponse(request, 'admin/stats.html', {
            'category_stats_course': category_stats_course ,
            'course_stats_lesson': course_stats_lesson
        })



admin_site = MyAdminSite()

admin_site.register(Category)
admin_site.register(Course)
admin_site.register(Lesson, LessonAdmin)
admin_site.register(Tag)

