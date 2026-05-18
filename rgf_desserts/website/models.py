from django.db import models


class Inquiry(models.Model):
    PACKAGE_CHOICES = [
        ('Package A - ₱4,500', 'Package A - ₱4,500'),
        ('Package B - ₱6,500', 'Package B - ₱6,500'),
        ('Package C - ₱8,300', 'Package C - ₱8,300'),
        ('Custom / Ask for Quote', 'Custom / Ask for Quote'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    package = models.CharField(max_length=100, choices=PACKAGE_CHOICES)
    event_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.package} ({self.created_at.strftime('%b %d, %Y')})"


class GalleryImage(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='gallery/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title or f"Image {self.pk}"


class Review(models.Model):
    customer_name = models.CharField(max_length=100)
    review_text = models.TextField()
    photo = models.ImageField(upload_to='reviews/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Review by {self.customer_name}"
