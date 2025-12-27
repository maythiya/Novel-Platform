from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField # เดี๋ยวเราต้องใช้ตัวนี้สำหรับเขียนนิยาย
from users.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="ชื่อหมวดหมู่")
    slug = models.SlugField(unique=True, blank=True, null=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Categories"

class Novel(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('completed', 'Completed'),
    )

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='novels')
    title = models.CharField(max_length=255, verbose_name="ชื่อเรื่อง")
    description = models.TextField(verbose_name="คำโปรย")
    cover_image = models.ImageField(upload_to='novel_covers/', default='default_cover.jpg', blank=True, null=True)
    
    # เชื่อมกับ Category (ใส่ null=True ไว้ก่อน เพื่อไม่ให้ error กับข้อมูลเก่า)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='novels')
    
    # สถิติ
    total_views = models.PositiveIntegerField(default=0)
    rating_avg = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_public = models.BooleanField(default=False, verbose_name="เผยแพร่สาธารณะ")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Chapter(models.Model):
    novel = models.ForeignKey(Novel, on_delete=models.CASCADE, related_name='chapters')
    title = models.CharField(max_length=255, verbose_name="ชื่อตอน")
    
    # เนื้อหา (ใช้ TextField ธรรมดาไปก่อน เดี๋ยวค่อยเปลี่ยนเป็น RichText)
    content = models.TextField(verbose_name="เนื้อหา") 
    
    chapter_number = models.PositiveIntegerField(verbose_name="ตอนที่")
    views = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['chapter_number']
        unique_together = ['novel', 'chapter_number']

    def __str__(self):
        return f"{self.novel.title} - ตอนที่ {self.chapter_number}: {self.title}"
    
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    novel = models.ForeignKey(Novel, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True) # กด fav เมื่อไหร่

    class Meta:
        unique_together = ('user', 'novel') # ป้องกันการกดซ้ำ (คนเดิม เรื่องเดิม มีได้แค่ 1 อัน)
        
# --- ส่วนที่เพิ่มใหม่: User Profile ---
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    pen_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="นามปากกา")
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True, verbose_name="รูปโปรไฟล์")
    bio = models.TextField(blank=True, null=True, verbose_name="เกี่ยวกับฉัน")
    facebook_link = models.URLField(blank=True, null=True, verbose_name="Facebook Link")
    twitter_link = models.URLField(blank=True, null=True, verbose_name="X (Twitter) Link")

    def __str__(self): return self.user.username

# สร้าง Profile ให้อัตโนมัติเมื่อมีการสร้าง User ใหม่
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()