from django.contrib import admin
from .models import Inquiry, GalleryImage, Review


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'package', 'event_date', 'created_at', 'is_read']
    list_filter = ['package', 'is_read', 'created_at']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at']
    ordering = ['-created_at']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_featured', 'uploaded_at']
    list_filter = ['is_featured']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'is_visible', 'created_at']
    list_filter = ['is_visible']
