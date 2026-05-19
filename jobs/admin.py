from django.contrib import admin
from .models import Job, JobApplication, SavedJob


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_by', 'level', 'budget', 'status', 'is_active', 'applications_count', 'views_count', 'created_at']
    list_filter = ['level', 'status', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'created_by__username']
    readonly_fields = ['views_count', 'applications_count', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = [
        ('Basic Information', {
            'fields': ('title', 'description', 'created_by')
        }),
        ('Job Details', {
            'fields': ('level', 'budget', 'category', 'skills_required', 'deadline', 'estimated_duration')
        }),
        ('Status', {
            'fields': ('status', 'is_active')
        }),
        ('Metrics', {
            'fields': ('views_count', 'applications_count')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    ]
    
    def get_readonly_fields(self, request, obj=None):
        # Make created_by readonly after creation
        if obj:
            return self.readonly_fields + ['created_by']
        return self.readonly_fields


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['freelancer', 'job_title', 'job_level', 'connects_spent', 'proposed_budget', 'status', 'applied_at']
    list_filter = ['status', 'applied_at', 'job__level']
    search_fields = ['freelancer__username', 'job__title', 'cover_letter']
    readonly_fields = ['connects_spent', 'applied_at', 'updated_at']
    date_hierarchy = 'applied_at'
    
    fieldsets = [
        ('Application', {
            'fields': ('job', 'freelancer')
        }),
        ('Proposal', {
            'fields': ('cover_letter', 'proposed_budget', 'estimated_delivery')
        }),
        ('Transaction', {
            'fields': ('connects_spent',)
        }),
        ('Status', {
            'fields': ('status', 'employer_notes')
        }),
        ('Timestamps', {
            'fields': ('applied_at', 'updated_at')
        }),
    ]
    
    def job_title(self, obj):
        return obj.job.title
    job_title.short_description = "Job"
    
    def job_level(self, obj):
        return obj.job.get_level_display()
    job_level.short_description = "Level"
    
    def get_readonly_fields(self, request, obj=None):
        # Make job and freelancer readonly after creation
        if obj:
            return self.readonly_fields + ['job', 'freelancer']
        return self.readonly_fields


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'job__title']
    readonly_fields = ['created_at']
