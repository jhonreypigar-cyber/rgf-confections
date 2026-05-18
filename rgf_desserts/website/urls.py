from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('packages/', views.packages, name='packages'),
    path('gallery/', views.gallery, name='gallery'),
    path('reviews/', views.reviews, name='reviews'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('owner-profile/', views.owner_profile, name='owner_profile'),

    # Owner auth
    path('owner/login/', views.owner_login, name='owner_login'),
    path('owner/logout/', views.owner_logout, name='owner_logout'),

    # Owner dashboard (protected)
    path('owner/dashboard/', views.dashboard, name='dashboard'),
    path('owner/inquiries/', views.manage_inquiries, name='manage_inquiries'),
    path('owner/inquiries/delete/<int:pk>/', views.delete_inquiry, name='delete_inquiry'),
    path('owner/gallery/', views.manage_gallery, name='manage_gallery'),
    path('owner/gallery/delete/<int:pk>/', views.delete_gallery_image, name='delete_gallery_image'),
]
