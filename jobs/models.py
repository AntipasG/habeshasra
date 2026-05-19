from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Job(models.Model):
    """
    Job posting model with tiered pricing
    """
    JOB_LEVELS = [
        ('entry', 'Entry'),
        ('standard', 'Standard'),
        ('premium', 'Premium'),
    ]
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    # Basic info
    title = models.CharField(max_length=200, help_text="Job title")
    description = models.TextField(help_text="Detailed job description")
    
    # Employer info
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='posted_jobs',
        help_text="Employer who posted the job"
    )
    
    # Job details
    level = models.CharField(
        max_length=20, 
        choices=JOB_LEVELS, 
        default='entry',
        help_text="Job tier determines application cost"
    )
    budget = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Job budget in ETB"
    )
    category = models.CharField(max_length=100, blank=True, help_text="Job category (e.g., Web Development, Design)")
    skills_required = models.TextField(blank=True, help_text="Required skills (comma-separated)")
    
    # Timeline
    deadline = models.DateField(null=True, blank=True, help_text="Application deadline")
    estimated_duration = models.CharField(max_length=100, blank=True, help_text="Expected duration (e.g., '2 weeks', '1 month')")
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    is_active = models.BooleanField(default=True, help_text="Is job accepting applications")
    
    # Metrics
    views_count = models.IntegerField(default=0, help_text="Number of times job was viewed")
    applications_count = models.IntegerField(default=0, help_text="Number of applications received")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['level', 'is_active']),
            models.Index(fields=['created_by', 'status']),
        ]
    
    def __str__(self):
        return f"{self.title} ({self.get_level_display()}) - {self.budget} ETB"
    
    def get_application_cost(self):
        """
        Return the connect cost to apply based on job level
        Entry: 4 connects
        Standard: 8-12 connects (we'll use 10)
        Premium: 14-20 connects (we'll use 16)
        """
        costs = {
            'entry': 4,
            'standard': 10,
            'premium': 16,
        }
        return costs.get(self.level, 4)
    
    def increment_views(self):
        """Increment view counter"""
        self.views_count += 1
        self.save(update_fields=['views_count'])
    
    def increment_applications(self):
        """Increment application counter"""
        self.applications_count += 1
        self.save(update_fields=['applications_count'])
    
    def is_open(self):
        """Check if job is open for applications"""
        return self.is_active and self.status == 'open'


class JobApplication(models.Model):
    """
    Job application model - tracks freelancer applications
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewing', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]
    
    # Core relationships
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    freelancer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='job_applications',
        help_text="Freelancer who applied"
    )
    
    # Application details
    cover_letter = models.TextField(help_text="Freelancer's cover letter / proposal")
    proposed_budget = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Freelancer's proposed budget in ETB"
    )
    estimated_delivery = models.CharField(max_length=100, blank=True, help_text="Estimated delivery time")
    
    # Connect transaction
    connects_spent = models.IntegerField(help_text="Number of connects spent on this application")
    
    # Status tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Employer feedback
    employer_notes = models.TextField(blank=True, help_text="Internal notes from employer")
    
    # Timestamps
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-applied_at']
        unique_together = ['job', 'freelancer']  # Prevent duplicate applications
        indexes = [
            models.Index(fields=['freelancer', 'status']),
            models.Index(fields=['job', 'status']),
        ]
    
    def __str__(self):
        return f"{self.freelancer.username} -> {self.job.title} ({self.get_status_display()})"
    
    def can_withdraw(self):
        """Check if application can be withdrawn"""
        return self.status in ['pending', 'reviewing']


class SavedJob(models.Model):
    """
    Allow freelancers to save/bookmark jobs
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='saved_jobs'
    )
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='saved_by')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'job']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} saved {self.job.title}"
