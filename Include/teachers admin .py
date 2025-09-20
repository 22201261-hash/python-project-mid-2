from django.contrib import admin
from django.utils.html import format_html
from .models import Teacher

class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'photo_preview')
    readonly_fields = ('photo_preview',)
    fields = ('name', 'age', 'email', 'photo', 'photo_preview')

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="150" height="150" style="object-fit:cover;" />',
                obj.photo.url
            )
        return "No photo"
    photo_preview.short_description = 'Preview'

admin.site.register(Teacher, TeacherAdmin)
