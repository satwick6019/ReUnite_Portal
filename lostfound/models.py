from django.db import models
from django.conf import settings

# Lost Item Model
class LostItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)  
    title = models.CharField(max_length=100)                  # Item name
    description = models.TextField()                          # Details about the item
    category = models.CharField(max_length=50)                # e.g. Phone, Bag, ID Card
    photo = models.ImageField(upload_to='lost_items/', blank=True, null=True)
    reward = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)  # optional reward
    status = models.CharField(max_length=20, default="Not Claimed")  # Not Claimed / Claimed
    created_at = models.DateTimeField(auto_now_add=True)      # When it was reported

    def __str__(self):
        return f"{self.title} ({self.status})"

# Found Item Model
class FoundItem(models.Model):
    name_of_finder = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='found_items/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
# from django.contrib.auth.models import User

# class FoundItem(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)  # ✅ new field
#     name_of_finder = models.CharField(max_length=100)
#     phone_number = models.CharField(max_length=15)
#     email = models.EmailField()
#     title = models.CharField(max_length=100)
#     description = models.TextField()
#     category = models.CharField(max_length=50)
#     photo = models.ImageField(upload_to='found_items/', blank=True, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Found: {self.title} by {self.name_of_finder}"