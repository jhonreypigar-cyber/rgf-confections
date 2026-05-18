from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Inquiry, GalleryImage, Review
from .forms import InquiryForm


# ─── PUBLIC VIEWS ────────────────────────────────────────────────────────────

def home(request):
    featured_images = GalleryImage.objects.filter(is_featured=True)[:6]
    reviews = Review.objects.filter(is_visible=True)[:4]
    return render(request, 'website/index.html', {
        'featured_images': featured_images,
        'reviews': reviews,
    })


def packages(request):
    return render(request, 'website/packages.html')


def gallery(request):
    images = GalleryImage.objects.all()  # your existing line
    static_images = ['b2','b3','b4','b5','b6','b7','c2','c3','c4','c5','c6','c7']
    return render(request, 'website/gallery.html', {
        'images': images,
        'static_images': static_images,  # add this
    })


def reviews(request):
    review_list = Review.objects.filter(is_visible=True)
    return render(request, 'website/reviews.html', {'reviews': review_list})


def contact(request):
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Thank you! Your inquiry has been sent. We'll get back to you shortly.")
            return redirect('contact')
        else:
            messages.error(request, "⚠️ Please fix the errors below and try again.")
    else:
        form = InquiryForm()
    return render(request, 'website/contact.html', {'form': form})


def about(request):
    return render(request, 'website/about.html')


def owner_profile(request):
    return render(request, 'website/owner.html')


# ─── OWNER AUTH VIEWS ────────────────────────────────────────────────────────

def owner_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, '❌ Invalid credentials or you are not authorized.')

    return render(request, 'website/owner_login.html')


def owner_logout(request):
    logout(request)
    return redirect('home')


# ─── OWNER DASHBOARD VIEWS (protected) ───────────────────────────────────────

@login_required
def dashboard(request):
    if not request.user.is_staff:
        return redirect('home')
    total_inquiries = Inquiry.objects.count()
    unread_inquiries = Inquiry.objects.filter(is_read=False).count()
    recent_inquiries = Inquiry.objects.all()[:5]
    total_gallery = GalleryImage.objects.count()
    return render(request, 'website/dashboard.html', {
        'total_inquiries': total_inquiries,
        'unread_inquiries': unread_inquiries,
        'recent_inquiries': recent_inquiries,
        'total_gallery': total_gallery,
    })


@login_required
def manage_inquiries(request):
    if not request.user.is_staff:
        return redirect('home')
    inquiries = Inquiry.objects.all()
    # Mark all as read when viewed
    Inquiry.objects.filter(is_read=False).update(is_read=True)
    return render(request, 'website/manage_inquiries.html', {'inquiries': inquiries})


@login_required
def delete_inquiry(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    try:
        inquiry = Inquiry.objects.get(pk=pk)
        inquiry.delete()
        messages.success(request, 'Inquiry deleted.')
    except Inquiry.DoesNotExist:
        messages.error(request, 'Inquiry not found.')
    return redirect('manage_inquiries')


@login_required
def manage_gallery(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        title = request.POST.get('title', '')
        is_featured = request.POST.get('is_featured') == 'on'
        image = request.FILES.get('image')
        if image:
            GalleryImage.objects.create(title=title, image=image, is_featured=is_featured)
            messages.success(request, '✅ Image uploaded successfully!')
        else:
            messages.error(request, '⚠️ Please select an image file.')
        return redirect('manage_gallery')

    images = GalleryImage.objects.all()
    return render(request, 'website/manage_gallery.html', {'images': images})


@login_required
def delete_gallery_image(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    try:
        img = GalleryImage.objects.get(pk=pk)
        img.image.delete()
        img.delete()
        messages.success(request, 'Image deleted.')
    except GalleryImage.DoesNotExist:
        messages.error(request, 'Image not found.')
    return redirect('manage_gallery')
