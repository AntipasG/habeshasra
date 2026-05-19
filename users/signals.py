from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, ConnectWallet, ConnectTransaction, ReferralCode
import random
import string


def generate_referral_code():
    """Generate a unique 6-character referral code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))


@receiver(post_save, sender=User)
def create_user_wallet(sender, instance, created, **kwargs):
    """
    Automatically create wallet and give 10 free connects when user signs up
    Also create referral code for the user
    """
    if created:
        # Create wallet with initial 10 connects
        wallet = ConnectWallet.objects.create(
            user=instance,
            balance=10,
            total_earned=10  # Count signup bonus as earned
        )
        
        # Create transaction record for signup bonus
        ConnectTransaction.objects.create(
            wallet=wallet,
            transaction_type='signup_bonus',
            amount=10,
            balance_before=0,
            balance_after=10,
            description="Welcome bonus - 10 free connects"
        )
        
        # Create unique referral code
        code = generate_referral_code()
        # Ensure uniqueness
        while ReferralCode.objects.filter(code=code).exists():
            code = generate_referral_code()
        
        ReferralCode.objects.create(
            user=instance,
            code=code
        )


@receiver(post_save, sender=User)
def save_user_wallet(sender, instance, **kwargs):
    """
    Ensure wallet exists (for users created before signal was added)
    """
    if not hasattr(instance, 'wallet'):
        ConnectWallet.objects.get_or_create(
            user=instance,
            defaults={'balance': 10, 'total_earned': 10}
        )
