echo "=== Thực thi migrate cơ sở dữ liệu ==="
python manage.py migrate

echo "=== Tạo superuser ==="
export DJANGO_SUPERUSER_USERNAME=admin
export DJANGO_SUPERUSER_EMAIL=admin@example.com
export DJANGO_SUPERUSER_PASSWORD=Admin@123

python manage.py createsuperuser --no-input || echo "SuperUser đã tồn tại!"

echo "=== Chèn dữ liệu mẫu ==="
python manage.py shell <<EOF
from Courses.models import Category, Course, Tag, Lesson, Comment, User

c1, _ = Category.objects.get_or_create(name='Software Engineering')
c2, _ = Category.objects.get_or_create(name='Artificial Intelligence')
c3, _ = Category.objects.get_or_create(name='Data Sciences')

co1, _ = Course.objects.get_or_create(subject='Introduction to SE', category=c1, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709564625/feofvm4kpodv2nhrddru.png'})
co2, _ = Course.objects.get_or_create(subject='Software Testing', category=c1, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
co3, _ = Course.objects.get_or_create(subject='Introduction to AI', category=c2, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709630366/yc4imfbm19napfehbcai.jpg'})
co4, _ = Course.objects.get_or_create(subject='Machine Learning', category=c1, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
co5, _ = Course.objects.get_or_create(subject='Deep Learning', category=c1, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565672/vk0boxfs3uvhwckcnioq.png'})
co6, _ = Course.objects.get_or_create(subject='Python Programming', category=c3, defaults={'description': 'demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})

t1, _ = Tag.objects.get_or_create(name='techniques')
t2, _ = Tag.objects.get_or_create(name='software')
t3, _ = Tag.objects.get_or_create(name='programming')

l1, _ = Lesson.objects.get_or_create(subject='SE Overview', course=co1, defaults={'content': 'Demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
l1.tags.add(t1, t2)

l2, _ = Lesson.objects.get_or_create(subject='Software Analysis', course=co1, defaults={'content': 'Demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
l2.tags.add(t2, t3)

l3, _ = Lesson.objects.get_or_create(subject='Software Design', course=co1, defaults={'content': 'Demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
l3.tags.add(t1, t2, t3)

l4, _ = Lesson.objects.get_or_create(subject='Black-box Testing', course=co2, defaults={'content': 'Demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})
l5, _ = Lesson.objects.get_or_create(subject='White-box Testing', course=co2, defaults={'content': 'Demo', 'image': 'https://res.cloudinary.com/dxxwcby8l/image/upload/v1709565062/rohn1l6xtpxedyqgyncs.png'})

u1, created1 = User.objects.get_or_create(username='dhthanh', defaults={'first_name': 'Thanh', 'last_name': 'Duong', 'email': 'dhthanhqa@gmail.com'})
if created1:
    u1.set_password('123456')
    u1.save()

u2, created2 = User.objects.get_or_create(username='thanhduong', defaults={'first_name': 'Alex', 'last_name': 'Duong', 'email': 'dhthanhit@gmail.com'})
if created2:
    u2.set_password('123456')
    u2.save()

Comment.objects.create(lesson=l1, user=u1, content='Good')
Comment.objects.create(lesson=l1, user=u2, content='Excellent')
Comment.objects.create(lesson=l1, user=u1, content='That is great!')
Comment.objects.create(lesson=l2, user=u1, content='This is so great')
EOF

echo "=== Chạy server Django ==="
python manage.py runserver