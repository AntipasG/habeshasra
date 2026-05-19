from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.http import Http404
from jobs.models import Job, JobApplication
from users.models import ConnectWallet, ConnectTransaction


def marketplace_home(request):
    """
    Homepage showing all active jobs
    """
    jobs = Job.objects.filter(is_active=True, status='open').select_related('created_by')
    
    # Add context for each job
    for job in jobs:
        job.application_cost = job.get_application_cost()
        # Check if current user has already applied
        if request.user.is_authenticated:
            job.user_has_applied = JobApplication.objects.filter(
                job=job, 
                freelancer=request.user
            ).exists()
        else:
            job.user_has_applied = False
    
    context = {
        'jobs': jobs,
        'total_jobs': jobs.count(),
    }
    return render(request, 'marketplace/job_list.html', context)


def job_detail(request, job_id):
    """
    Job detail page with application option
    """
    job = get_object_or_404(Job, id=job_id)
    
    # Increment view counter
    job.increment_views()
    
    # Check if user has already applied
    user_has_applied = False
    user_application = None
    if request.user.is_authenticated:
        try:
            user_application = JobApplication.objects.get(job=job, freelancer=request.user)
            user_has_applied = True
        except JobApplication.DoesNotExist:
            pass
    
    # Get application cost
    application_cost = job.get_application_cost()
    
    # Check if user can afford
    can_afford = False
    if request.user.is_authenticated and hasattr(request.user, 'wallet'):
        can_afford = request.user.wallet.can_afford(application_cost)
    
    context = {
        'job': job,
        'application_cost': application_cost,
        'user_has_applied': user_has_applied,
        'user_application': user_application,
        'can_afford': can_afford,
    }
    return render(request, 'marketplace/job_detail.html', context)


@login_required
def apply_to_job(request, job_id):
    """
    Handle job application with connect deduction and validation
    """
    job = get_object_or_404(Job, id=job_id)
    
    # Validation 1: Check if job is open
    if not job.is_open():
        messages.error(request, "This job is no longer accepting applications.")
        return redirect('job_detail', job_id=job_id)
    
    # Validation 2: Only freelancers can apply
    if not request.user.is_freelancer():
        messages.error(request, "Only freelancers can apply to jobs. Please update your profile.")
        return redirect('job_detail', job_id=job_id)
    
    # Validation 3: Can't apply to own job (if employer posts as freelancer somehow)
    if job.created_by == request.user:
        messages.error(request, "You cannot apply to your own job.")
        return redirect('job_detail', job_id=job_id)
    
    # Validation 4: Check if already applied
    if JobApplication.objects.filter(job=job, freelancer=request.user).exists():
        messages.warning(request, "You have already applied to this job.")
        return redirect('job_detail', job_id=job_id)
    
    # Get application cost
    application_cost = job.get_application_cost()
    
    # Get or create wallet
    wallet, created = ConnectWallet.objects.get_or_create(
        user=request.user,
        defaults={'balance': 0}
    )
    
    # Validation 5: Check if user has enough connects
    if not wallet.can_afford(application_cost):
        messages.error(
            request, 
            f"Insufficient connects. You need {application_cost} connects but only have {wallet.balance}. "
            f"Please purchase more connects to apply."
        )
        return redirect('job_detail', job_id=job_id)
    
    # Handle POST request (form submission)
    if request.method == 'POST':
        cover_letter = request.POST.get('cover_letter', '').strip()
        proposed_budget = request.POST.get('proposed_budget', '').strip()
        estimated_delivery = request.POST.get('estimated_delivery', '').strip()
        
        # Validation: Required fields
        if not cover_letter:
            messages.error(request, "Please provide a cover letter.")
            return redirect('job_detail', job_id=job_id)
        
        if not proposed_budget:
            messages.error(request, "Please provide your proposed budget.")
            return redirect('job_detail', job_id=job_id)
        
        try:
            proposed_budget = float(proposed_budget)
            if proposed_budget <= 0:
                raise ValueError("Budget must be positive")
        except (ValueError, TypeError):
            messages.error(request, "Please provide a valid budget amount.")
            return redirect('job_detail', job_id=job_id)
        
        # Use atomic transaction to ensure data consistency
        try:
            with transaction.atomic():
                # Deduct connects from wallet
                balance_before = wallet.balance
                success = wallet.deduct_connects(application_cost)
                
                if not success:
                    messages.error(request, "Failed to deduct connects. Please try again.")
                    return redirect('job_detail', job_id=job_id)
                
                balance_after = wallet.balance
                
                # Create job application
                application = JobApplication.objects.create(
                    job=job,
                    freelancer=request.user,
                    cover_letter=cover_letter,
                    proposed_budget=proposed_budget,
                    estimated_delivery=estimated_delivery,
                    connects_spent=application_cost,
                    status='pending'
                )
                
                # Create transaction record
                ConnectTransaction.objects.create(
                    wallet=wallet,
                    transaction_type='job_application',
                    amount=-application_cost,  # Negative for deduction
                    balance_before=balance_before,
                    balance_after=balance_after,
                    job=job,
                    description=f"Applied to: {job.title}"
                )
                
                # Increment job's application counter
                job.increment_applications()
                
                messages.success(
                    request,
                    f"Application submitted successfully! {application_cost} connects deducted. "
                    f"Remaining balance: {wallet.balance} connects."
                )
                return redirect('my_applications')
                
        except Exception as e:
            messages.error(request, f"An error occurred while processing your application: {str(e)}")
            return redirect('job_detail', job_id=job_id)
    
    # GET request - show application form
    context = {
        'job': job,
        'application_cost': application_cost,
        'wallet_balance': wallet.balance,
    }
    return render(request, 'marketplace/apply_form.html', context)


@login_required
def my_applications(request):
    """
    Show user's job applications
    """
    if not request.user.is_freelancer():
        messages.warning(request, "This page is for freelancers only.")
        return redirect('marketplace_home')
    
    applications = JobApplication.objects.filter(
        freelancer=request.user
    ).select_related('job', 'job__created_by').order_by('-applied_at')
    
    context = {
        'applications': applications,
        'total_applications': applications.count(),
    }
    return render(request, 'marketplace/my_applications.html', context)


@login_required
def my_wallet(request):
    """
    Show user's connect wallet and transaction history
    """
    wallet, created = ConnectWallet.objects.get_or_create(
        user=request.user,
        defaults={'balance': 0}
    )
    
    transactions = ConnectTransaction.objects.filter(
        wallet=wallet
    ).select_related('job').order_by('-created_at')[:50]  # Last 50 transactions
    
    context = {
        'wallet': wallet,
        'transactions': transactions,
        'connect_value_etb': 5,  # 1 connect = 5 ETB
    }
    return render(request, 'marketplace/wallet.html', context)


@login_required
def dashboard(request):
    """
    User dashboard - shows different content for freelancers vs employers
    """
    wallet = None
    if hasattr(request.user, 'wallet'):
        wallet = request.user.wallet
    else:
        wallet, created = ConnectWallet.objects.get_or_create(
            user=request.user,
            defaults={'balance': 0}
        )
    
    if request.user.is_freelancer():
        # Freelancer dashboard
        applications = JobApplication.objects.filter(
            freelancer=request.user
        ).select_related('job')[:5]  # Recent 5
        
        recent_jobs = Job.objects.filter(
            is_active=True, 
            status='open'
        ).order_by('-created_at')[:5]
        
        context = {
            'wallet': wallet,
            'applications': applications,
            'recent_jobs': recent_jobs,
            'total_applications': JobApplication.objects.filter(freelancer=request.user).count(),
        }
        return render(request, 'marketplace/dashboard_freelancer.html', context)
    
    elif request.user.is_employer():
        # Employer dashboard
        my_jobs = Job.objects.filter(created_by=request.user).order_by('-created_at')[:5]
        
        received_applications = JobApplication.objects.filter(
            job__created_by=request.user
        ).select_related('freelancer', 'job').order_by('-applied_at')[:10]
        
        context = {
            'wallet': wallet,
            'my_jobs': my_jobs,
            'received_applications': received_applications,
            'total_jobs_posted': Job.objects.filter(created_by=request.user).count(),
            'total_applications_received': JobApplication.objects.filter(job__created_by=request.user).count(),
        }
        return render(request, 'marketplace/dashboard_employer.html', context)
    
    else:
        # Default dashboard
        context = {
            'wallet': wallet,
        }
        return render(request, 'marketplace/dashboard.html', context)
