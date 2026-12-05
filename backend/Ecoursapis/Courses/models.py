from django.contrib.auth import user_logged_out
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.deletion import CASCADE


class User(AbstractUser):
    pass


class BaseModel(models.Model):
    create_date = models.DateTimeField(auto_now_add=True, null=True)
    update_date = models.DateTimeField(auto_now = True, null=True)
    active = models.BooleanField(default=True)

    class Meta:
        abstract = True


# Create your models here.
class Category(BaseModel):
    name = models.CharField(max_length=100)

    def __str__(selfs):
        return selfs.name


class Course(BaseModel):
    subject = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='course/%Y/%m')

    category = models.ForeignKey(Category, on_delete=models.PROTECT)

    def __str__(self):
        return self.subject

    class Meta:
        unique_together = ('subject','category')


class Lesson(BaseModel):
    subject = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='lesson/%Y/%m')

    course= models.ForeignKey(Course, on_delete=CASCADE)
    tag = models.ManyToManyField('Tag')

    def __str__(self):
        return self.subject


class Tag(BaseModel):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Interaction(BaseModel):

    user = models.ForeignKey(User, on_delete=CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=CASCADE)

    class Meta:
        abstract = True


class Comment(Interaction):
    content = models.CharField(max_length=255, null=False)

    def __str__(self):
        return self.content


class Like(Interaction):
    class Meta:
        unique_together = ('lesson','user')