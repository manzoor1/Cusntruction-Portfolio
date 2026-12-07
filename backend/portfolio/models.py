from django.core.validators import MinValueValidator
from django.db import models
class Project(models.Model):
    class Status(models.TextChoices):
        COMPLETED = "Completed", "Completed"
        IN_PROGRESS = "In Progress", "In Progress"
        HANDED_OVER = "Charged & Handed Over", "Charged & Handed Over"
        CIVIL_ELECTRICAL = "Civil & Electrical", "Civil & Electrical"
    title = models.CharField(max_length=180)
    location = models.CharField(max_length=180)
    capacity_mw = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=32, choices=Status.choices)
    work_done = models.TextField(blank=True)
    client = models.CharField(max_length=180, blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    is_seed = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
    def delete(self, *args, **kwargs):
        if self.image: self.image.delete(save=False)
        return super().delete(*args, **kwargs)
class TeamRole(models.Model):
    role = models.CharField(max_length=100)
    count = models.PositiveIntegerField()
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.role
class Tool(models.Model):
    name = models.CharField(max_length=120)
    quantity = models.CharField(max_length=30)
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.name
class Enquiry(models.Model):
    class Status(models.TextChoices):
        NEW = "New", "New"
        CONTACTED = "Contacted", "Contacted"
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    message = models.TextField(max_length=3000)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name} — {self.created_at:%Y-%m-%d}"
