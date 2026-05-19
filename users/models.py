from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class User(AbstractUser):
    """
    Custom User model with role-based system
    """
    USER_TYPE_CHOICES = [
        ('freelancer', 'Freelancer'),
        ('employer', 'Employer'),
    ]
    
    user_type = models.CharField(
        max_length=20, 
        choices=USER_TYPE_CHOICES,
        default='freelancer',
        help_text="User role: Freelancer can apply to jobs, Employer can post jobs"
    )
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    bio = models.TextField(blank=True, null=True, help_text="User bio or description")
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True, help_text="City/Region in Ethiopia")
    
    # Verification status
    is_verified = models.BooleanField(default=False, help_text="Email/Phone verified")
    is_profile_complete = models.BooleanField(default=False, help_text="Has user completed their profile")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"
    
    def is_freelancer(self):
        return self.user_type == 'freelancer'
    
    def is_employer(self):
        return self.user_type == 'employer'


class ConnectWallet(models.Model):
    """
    Connect wallet system for users
    1 Connect = 5 ETB
    Free users get 10 connects on signup
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='wallet')
    balance = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Current connect balance"
    )
    total_earned = models.IntegerField(default=0, help_text="Total connects earned (referrals, bonuses)")
    total_purchased = models.IntegerField(default=0, help_text="Total connects purchased")
    total_spent = models.IntegerField(default=0, help_text="Total connects spent on job applications")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username}'s Wallet - {self.balance} connects"
    
    def add_connects(self, amount, transaction_type='purchase'):
        """Add connects to wallet"""
        self.balance += amount
        if transaction_type == 'purchase':
            self.total_purchased += amount
        else:
            self.total_earned += amount
        self.save()
    
    def deduct_connects(self, amount):
        """Deduct connects from wallet"""
        if self.balance >= amount:
            self.balance -= amount
            self.total_spent += amount
            self.save()
            return True
        return False
    
    def can_afford(self, amount):
        """Check if user has enough connects"""
        return self.balance >= amount


class ConnectTransaction(models.Model):
    """
    Transaction history for connect operations
    """
    TRANSACTION_TYPES = [
        ('signup_bonus', 'Signup Bonus'),
        ('referral_bonus', 'Referral Bonus'),
        ('purchase', 'Purchase'),
        ('job_application', 'Job Application'),
        ('refund', 'Refund'),
        ('admin_adjustment', 'Admin Adjustment'),
    ]
    
    wallet = models.ForeignKey(ConnectWallet, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    amount = models.IntegerField(help_text="Positive for credit, negative for debit")
    balance_before = models.IntegerField(help_text="Balance before transaction")
    balance_after = models.IntegerField(help_text="Balance after transaction")
    
    # Optional references
    job = models.ForeignKey('jobs.Job', on_delete=models.SET_NULL, null=True, blank=True, help_text="Related job if applicable")
    description = models.TextField(blank=True, help_text="Transaction description")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        sign = '+' if self.amount > 0 else ''
        return f"{self.wallet.user.username} - {sign}{self.amount} connects ({self.get_transaction_type_display()})"


class ReferralCode(models.Model):
    """
    Referral system for users to earn connects
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='referral_code')
    code = models.CharField(max_length=10, unique=True, help_text="Unique referral code")
    referrals_count = models.IntegerField(default=0, help_text="Number of successful referrals")
    connects_earned = models.IntegerField(default=0, help_text="Total connects earned from referrals")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.code} ({self.referrals_count} referrals)"


class Referral(models.Model):
    """
    Track individual referrals
    """
    referrer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='referrals_made')
    referred_user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='referred_by')
    connects_awarded = models.IntegerField(default=5, help_text="Connects given to referrer")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.referrer.username} referred {self.referred_user.username}"
