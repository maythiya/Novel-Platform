from django.urls import path
from . import views

urlpatterns = [
    # General
    path('', views.home, name='home'),
    path('search/', views.search, name='search'), # <--- เพิ่ม Search
    path('bookshelf/', views.bookshelf, name='bookshelf'), # <--- เพิ่ม Bookshelf
    
    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Reading
    path('<int:id>/', views.novel_detail, name='novel_detail'),
    path('<int:id>/favorite/', views.toggle_favorite, name='toggle_favorite'), # <--- ปุ่ม Fav
    path('chapter/<int:id>/', views.chapter_read, name='chapter_read'),

    # Writer System
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create/', views.create_novel, name='create_novel'),
    path('<int:id>/edit/', views.edit_novel, name='edit_novel'),
    path('<int:novel_id>/add-chapter/', views.add_chapter, name='add_chapter'),

    # path แก้ไขโปรไฟล์
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]