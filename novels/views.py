from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.db.models import Q  # <--- ใช้สำหรับระบบค้นหา
from .models import Novel, Category, Chapter, Favorite, UserProfile # <--- Import ครบแล้ว
from .forms import NovelForm, ChapterForm, UserProfileForm, UserRegisterForm, UserLoginForm

# --- หน้าบ้าน ---
def home(request):
    # 1. ดึง Top 5 นิยายที่มีคนอ่านเยอะสุด (สำหรับ Carousel)
    top_novels = Novel.objects.filter(is_public=True).order_by('-total_views')[:5]
    
    # 2. นิยายอัปเดตล่าสุด (ส่วนเนื้อหาข้างล่าง)
    novels = Novel.objects.filter(is_public=True).order_by('-updated_at')
    
    categories = Category.objects.all()
    return render(request, 'home.html', {
        'top_novels': top_novels,
        'novels': novels, 
        'categories': categories
    })
def novel_detail(request, id):
    novel = get_object_or_404(Novel, id=id)
    novel.total_views += 1 # เพิ่มยอดวิวทุกครั้งที่เข้าดูหน้าหลัก (แบบง่าย)
    novel.save()

    chapters = novel.chapters.all().order_by('chapter_number')
    
    # เช็คว่า User กด Fav เรื่องนี้หรือยัง
    is_favorited = False
    if request.user.is_authenticated:
        is_favorited = Favorite.objects.filter(user=request.user, novel=novel).exists()

    return render(request, 'novel_detail.html', {
        'novel': novel,
        'chapters': chapters,
        'is_favorited': is_favorited,
        'author_other_novels': author_other_novels,
        'has_more_novels': has_more_novels
    })

def chapter_read(request, id):
    chapter = get_object_or_404(Chapter, id=id)
    novel = chapter.novel
    chapter.views += 1
    chapter.save()

    prev_chapter = novel.chapters.filter(chapter_number__lt=chapter.chapter_number).order_by('-chapter_number').first()
    next_chapter = novel.chapters.filter(chapter_number__gt=chapter.chapter_number).order_by('chapter_number').first()
    return render(request, 'chapter_read.html', {
        'chapter': chapter, 'novel': novel,
        'prev_chapter': prev_chapter, 'next_chapter': next_chapter,
    })

# --- ระบบค้นหา (Search) ---
def search(request):
    query = request.GET.get('q')
    if query:
        # ค้นหาจาก ชื่อเรื่อง หรือ ชื่อคนแต่ง หรือ นามปากกา
        novels = Novel.objects.filter(
            Q(title__icontains=query) | 
            Q(author__username__icontains=query) | 
            Q(author__profile__pen_name__icontains=query),
            is_public=True
        )
    else:
        novels = Novel.objects.none()
    return render(request, 'search_results.html', {'novels': novels, 'query': query})

# --- ระบบชั้นหนังสือ (Bookshelf) ---
@login_required
def toggle_favorite(request, id):
    novel = get_object_or_404(Novel, id=id)
    favorite = Favorite.objects.filter(user=request.user, novel=novel).first()
    if favorite:
        favorite.delete()
    else:
        Favorite.objects.create(user=request.user, novel=novel)
    return redirect('novel_detail', id=id)

@login_required
def bookshelf(request):
    favorites = request.user.favorites.select_related('novel').order_by('-created_at')
    return render(request, 'bookshelf.html', {'favorites': favorites})

# --- ระบบสมาชิก (Auth) ---
def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if 'next' in request.POST: return redirect(request.POST.get('next'))
            return redirect('dashboard')
    else:
        form = UserLoginForm()
    return render(request, 'registration/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

# --- ระบบนักเขียน (Writer Dashboard) ---
@login_required
def dashboard(request):
    my_novels = Novel.objects.filter(author=request.user).order_by('-updated_at')
    return render(request, 'writer/dashboard.html', {'my_novels': my_novels})

@login_required
def create_novel(request):
    if request.method == 'POST':
        form = NovelForm(request.POST, request.FILES)
        if form.is_valid():
            novel = form.save(commit=False)
            novel.author = request.user
            novel.save()
            return redirect('dashboard')
    else:
        form = NovelForm()
    return render(request, 'writer/novel_form.html', {'form': form, 'title': 'สร้างนิยายเรื่องใหม่'})

@login_required
def edit_novel(request, id):
    novel = get_object_or_404(Novel, id=id, author=request.user)
    if request.method == 'POST':
        form = NovelForm(request.POST, request.FILES, instance=novel)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = NovelForm(instance=novel)
    chapters = novel.chapters.all().order_by('chapter_number')
    return render(request, 'writer/novel_form.html', {'form': form, 'title': 'แก้ไขข้อมูลนิยาย', 'novel': novel, 'chapters': chapters})

@login_required
def add_chapter(request, novel_id):
    novel = get_object_or_404(Novel, id=novel_id, author=request.user)
    if request.method == 'POST':
        form = ChapterForm(request.POST)
        if form.is_valid():
            chapter = form.save(commit=False)
            chapter.novel = novel
            chapter.save()
            return redirect('edit_novel', id=novel.id)
    else:
        last_chapter = novel.chapters.order_by('-chapter_number').first()
        next_num = 1 if not last_chapter else last_chapter.chapter_number + 1
        form = ChapterForm(initial={'chapter_number': next_num})
    return render(request, 'writer/chapter_form.html', {'form': form, 'novel': novel})

# --- เพิ่ม View สำหรับแก้ไขโปรไฟล์ ---
@login_required
def edit_profile(request):
    # ตรวจสอบว่ามี profile หรือยัง ถ้ายังให้สร้างใหม่ (กันเหนียว)
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard') # บันทึกเสร็จกลับไปหน้า Dashboard
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'writer/profile_form.html', {'form': form})