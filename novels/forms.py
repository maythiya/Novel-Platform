from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Novel, Chapter, UserProfile

class NovelForm(forms.ModelForm):
    class Meta:
        model = Novel
        fields = ['title', 'category', 'description', 'cover_image', 'is_public', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:text-white', 'placeholder': 'ชื่อเรื่อง...'}),
            'category': forms.Select(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:border-gray-600 dark:text-white'}),
            'description': forms.Textarea(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:border-gray-600 dark:text-white', 'rows': 4, 'placeholder': 'คำโปรยย่อๆ...'}),
            'cover_image': forms.FileInput(attrs={'class': 'block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-indigo-50 file:text-indigo-700 hover:file:bg-indigo-100 dark:file:bg-gray-700 dark:file:text-gray-300'}),
            'status': forms.Select(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:border-gray-600 dark:text-white'}),
        }
        labels = {
            'title': 'ชื่อเรื่อง',
            'category': 'หมวดหมู่',
            'description': 'เรื่องย่อ / คำโปรย',
            'cover_image': 'รูปปก (ถ้ามี)',
            'is_public': 'เผยแพร่ทันที',
            'status': 'สถานะเรื่อง'
        }

class ChapterForm(forms.ModelForm):
    class Meta:
        model = Chapter
        fields = ['title', 'content', 'chapter_number']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg mb-4 focus:ring-2 focus:ring-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:text-white', 'placeholder': 'ชื่อตอน...'}),
            'chapter_number': forms.NumberInput(attrs={'class': 'w-32 px-4 py-2 border rounded-lg mb-4 dark:bg-gray-700 dark:border-gray-600 dark:text-white'}),
            'content': forms.Textarea(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:text-white font-serif text-lg leading-relaxed', 'rows': 20, 'placeholder': 'เริ่มเขียนนิยายของคุณที่นี่...'}),
        }
        labels = {
            'title': 'ชื่อตอน',
            'chapter_number': 'ตอนที่',
            'content': 'เนื้อหา'
        }

class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email'] # ให้กรอก username กับ email
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:text-white transition'
            })

class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:text-white transition'
            })

# --- เพิ่มฟอร์มแก้ไขโปรไฟล์ ---
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['pen_name', 'profile_image', 'bio', 'facebook_link', 'twitter_link']
        widgets = {
            'pen_name': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:text-white', 'placeholder': 'นามปากกา (ถ้ามี)'}),
            'bio': forms.Textarea(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:text-white', 'rows': 3, 'placeholder': 'แนะนำตัวสั้นๆ...'}),
            'facebook_link': forms.URLInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:text-white', 'placeholder': 'https://facebook.com/...'}),
            'twitter_link': forms.URLInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg dark:bg-gray-700 dark:text-white', 'placeholder': 'https://twitter.com/...'}),
            'profile_image': forms.FileInput(attrs={'class': 'block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:bg-indigo-50 file:text-indigo-700'}),
        }