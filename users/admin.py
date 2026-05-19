from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, ConnectWallet, ConnectTransaction, ReferralCode, Referral


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'user_type', 'is_verified', 'get_wallet_balance', 'created_at']
    list_filter = ['user_type', 'is_verified', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'phone_number']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Fields', {
            'fields': ('user_type', 'phone_number', 'bio', 'profile_picture', 'location', 'is_verified', 'is_profile_complete')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Custom Fields', {
            'fields': ('user_type', 'email', 'phone_number')
        }),
    )
    
    def get_wallet_balance(self, obj):
        if hasattr(obj, 'wallet'):
            return f"{obj.wallet.balance} connects"
        return "No wallet"
    get_wallet_balance.short_description = "Connect Balance"


@admin.register(ConnectWallet)
class ConnectWalletAdmin(admin.ModelAdmin):
    list_display = ['user', 'balance', 'total_purchased', 'total_earned', 'total_spent', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = [
        ('User', {
            'fields': ('user',)
        }),
        ('Balance', {
            'fields': ('balance',)
        }),
        ('Statistics', {
            'fields': ('total_purchased', 'total_earned', 'total_spent')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    ]


@admin.register(ConnectTransaction)
class ConnectTransactionAdmin(admin.ModelAdmin):
    list_display = ['wallet_user', 'transaction_type', 'amount', 'balance_before', 'balance_after', 'created_at']
    list_filter = ['transaction_type', 'created_at']
    search_fields = ['wallet__user__username', 'description']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    def wallet_user(self, obj):
        return obj.wallet.user.username
    wallet_user.short_description = "User"


@admin.register(ReferralCode)
class ReferralCodeAdmin(admin.ModelAdmin):
    list_display = ['user', 'code', 'referrals_count', 'connects_earned', 'created_at']
    search_fields = ['user__username', 'code']
    readonly_fields = ['created_at']


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ['referrer', 'referred_user', 'connects_awarded', 'created_at']
    list_filter = ['created_at']
    search_fields = ['referrer__username', 'referred_user__username']
    readonly_fields = ['created_at']
