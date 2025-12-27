from django.contrib import admin
from .models import Novel, Category, Chapter

# ปรับแต่งหน้าตาตารางนิยายใน Admin
class NovelAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'is_public', 'updated_at')
    list_filter = ('status', 'is_public')
    search_fields = ('title', 'description')

# ลงทะเบียนให้ Admin เห็น
admin.site.register(Category)
admin.site.register(Novel, NovelAdmin)
admin.site.register(Chapter)