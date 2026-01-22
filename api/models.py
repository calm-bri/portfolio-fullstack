from django.db import models

class Skill(models.Model):
    # Categorize skills for easier filtering on frontend
    CATEGORY_CHOICES = [
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('ai', 'AI/ML'),
        ('tools', 'Tools'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField(default=0, help_text="Percentage 0-100")

    def __str__(self):
        return self.name

class Project(models.Model):
    STATUS_CHOICES = [
        ('live', 'Live'),
        ('in_progress', 'In Progress'),
    ]
    
    title = models.CharField(max_length=200)
    short_description = models.TextField(max_length=500)
    detailed_description = models.TextField()
    # Storing tech stack as a JSON list (e.g., ["React", "Django"])
    tech_stack = models.JSONField(default=list)
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    view_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at'] # Newest projects first

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"