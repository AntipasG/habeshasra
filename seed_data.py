#!/usr/bin/env python
"""
Seed script to populate database with test data
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'habeshasra.settings')
django.setup()

from django.contrib.auth import get_user_model
from jobs.models import Job, JobApplication
from users.models import ConnectWallet, ConnectTransaction

User = get_user_model()

print("🌱 Seeding database with test data...")

# Create test users
print("\n👤 Creating test users...")

# Employer user
employer, created = User.objects.get_or_create(
    username='employer1',
    defaults={
        'email': 'employer@test.com',
        'user_type': 'employer',
        'first_name': 'Abebe',
        'last_name': 'Kebede',
        'location': 'Addis Ababa',
        'is_verified': True,
    }
)
if created:
    employer.set_password('password123')
    employer.save()
    print(f"✅ Created employer: {employer.username}")
else:
    print(f"ℹ️  Employer already exists: {employer.username}")

# Freelancer users
freelancer1, created = User.objects.get_or_create(
    username='freelancer1',
    defaults={
        'email': 'freelancer1@test.com',
        'user_type': 'freelancer',
        'first_name': 'Tigist',
        'last_name': 'Alemayehu',
        'location': 'Addis Ababa',
        'bio': 'Full-stack developer with 5 years experience in Django and React',
        'is_verified': True,
    }
)
if created:
    freelancer1.set_password('password123')
    freelancer1.save()
    print(f"✅ Created freelancer: {freelancer1.username}")
else:
    print(f"ℹ️  Freelancer already exists: {freelancer1.username}")

freelancer2, created = User.objects.get_or_create(
    username='freelancer2',
    defaults={
        'email': 'freelancer2@test.com',
        'user_type': 'freelancer',
        'first_name': 'Yohannes',
        'last_name': 'Tadesse',
        'location': 'Bahir Dar',
        'bio': 'UI/UX Designer and Graphic Artist',
        'is_verified': True,
    }
)
if created:
    freelancer2.set_password('password123')
    freelancer2.save()
    print(f"✅ Created freelancer: {freelancer2.username}")
else:
    print(f"ℹ️  Freelancer already exists: {freelancer2.username}")

# Verify wallets were created by signal
print("\n💰 Checking wallets...")
for user in [employer, freelancer1, freelancer2]:
    wallet = ConnectWallet.objects.get(user=user)
    print(f"   {user.username}: {wallet.balance} connects")

# Create test jobs
print("\n💼 Creating test jobs...")

job1, created = Job.objects.get_or_create(
    title="Build E-commerce Website for Ethiopian Market",
    defaults={
        'description': '''We need a full-featured e-commerce website for selling Ethiopian traditional clothing.

Requirements:
- Django backend with REST API
- React frontend
- Payment integration (Telebirr, CBE Birr)
- Product catalog with images
- Shopping cart and checkout
- Order management system
- Admin dashboard
- Mobile responsive design

Skills needed: Django, React, PostgreSQL, Payment Gateway Integration

Please include your portfolio and timeline in your proposal.''',
        'created_by': employer,
        'level': 'premium',
        'budget': 50000,
        'category': 'Web Development',
        'skills_required': 'Django, React, PostgreSQL, REST API, Payment Integration',
        'estimated_duration': '2-3 months',
        'is_active': True,
        'status': 'open',
    }
)
if created:
    print(f"✅ Created job: {job1.title[:50]}...")
else:
    print(f"ℹ️  Job already exists: {job1.title[:50]}...")

job2, created = Job.objects.get_or_create(
    title="Mobile App Development - Food Delivery",
    defaults={
        'description': '''Looking for an experienced mobile app developer to build a food delivery app for Addis Ababa.

Features needed:
- User app (iOS & Android)
- Restaurant partner app
- Delivery driver app
- Real-time tracking
- Payment integration
- Push notifications
- Order management

Technology: Flutter or React Native

Timeline: 3-4 months''',
        'created_by': employer,
        'level': 'premium',
        'budget': 75000,
        'category': 'Mobile Development',
        'skills_required': 'Flutter, Firebase, Google Maps API, Payment Integration',
        'estimated_duration': '3-4 months',
        'is_active': True,
        'status': 'open',
    }
)
if created:
    print(f"✅ Created job: {job2.title[:50]}...")
else:
    print(f"ℹ️  Job already exists: {job2.title[:50]}...")

job3, created = Job.objects.get_or_create(
    title="Logo Design for Coffee Export Company",
    defaults={
        'description': '''Need a professional logo for our Ethiopian coffee export company.

Requirements:
- Modern and professional design
- Reflects Ethiopian coffee heritage
- Works in color and black/white
- Multiple format delivery (AI, PNG, SVG)
- 3 initial concepts
- Unlimited revisions

Please share your portfolio.''',
        'created_by': employer,
        'level': 'entry',
        'budget': 3000,
        'category': 'Graphic Design',
        'skills_required': 'Adobe Illustrator, Logo Design, Brand Identity',
        'estimated_duration': '1 week',
        'is_active': True,
        'status': 'open',
    }
)
if created:
    print(f"✅ Created job: {job3.title[:50]}...")
else:
    print(f"ℹ️  Job already exists: {job3.title[:50]}...")

job4, created = Job.objects.get_or_create(
    title="WordPress Website Maintenance",
    defaults={
        'description': '''Looking for ongoing WordPress maintenance for our business website.

Tasks:
- Regular updates (plugins, themes, core)
- Security monitoring
- Backup management
- Performance optimization
- Bug fixes
- Content updates as needed

Monthly retainer: 5000 ETB/month

Must be available during Ethiopian business hours.''',
        'created_by': employer,
        'level': 'standard',
        'budget': 5000,
        'category': 'Website Maintenance',
        'skills_required': 'WordPress, PHP, cPanel, Security',
        'estimated_duration': 'Ongoing',
        'is_active': True,
        'status': 'open',
    }
)
if created:
    print(f"✅ Created job: {job4.title[:50]}...")
else:
    print(f"ℹ️  Job already exists: {job4.title[:50]}...")

job5, created = Job.objects.get_or_create(
    title="Data Entry - Product Catalog",
    defaults={
        'description': '''Need someone to input 500 product details into our database.

Details to input:
- Product name
- Description
- Price
- Category
- Images (provided)
- Specifications

Should take 2-3 days for someone experienced.

Amharic typing required.''',
        'created_by': employer,
        'level': 'entry',
        'budget': 2000,
        'category': 'Data Entry',
        'skills_required': 'Data Entry, Excel, Amharic Typing',
        'estimated_duration': '2-3 days',
        'is_active': True,
        'status': 'open',
    }
)
if created:
    print(f"✅ Created job: {job5.title[:50]}...")
else:
    print(f"ℹ️  Job already exists: {job5.title[:50]}...")

# Create a sample application
print("\n📝 Creating sample application...")

# Check if freelancer1 has enough connects
wallet = freelancer1.wallet
if wallet.balance >= 4:
    app, created = JobApplication.objects.get_or_create(
        job=job3,
        freelancer=freelancer1,
        defaults={
            'cover_letter': '''Hello,

I'm Tigist, a professional graphic designer with over 5 years of experience creating logos for Ethiopian businesses. I've worked with several coffee companies and understand the importance of reflecting our rich coffee heritage in branding.

My approach:
1. Research your company and Ethiopian coffee culture
2. Present 3 unique concepts within 3 days
3. Refine your favorite design
4. Deliver all formats ready for use

I've attached my portfolio showcasing similar work for Ethiopian companies.

Looking forward to working with you!

Best regards,
Tigist''',
            'proposed_budget': 2800,
            'estimated_delivery': '5 days',
            'connects_spent': 4,
            'status': 'pending',
        }
    )
    
    if created:
        # Deduct connects if this is a new application
        wallet.balance -= 4
        wallet.total_spent += 4
        wallet.save()
        
        # Create transaction
        ConnectTransaction.objects.create(
            wallet=wallet,
            transaction_type='job_application',
            amount=-4,
            balance_before=wallet.balance + 4,
            balance_after=wallet.balance,
            job=job3,
            description=f"Applied to: {job3.title}"
        )
        
        # Increment job application count
        job3.applications_count += 1
        job3.save()
        
        print(f"✅ Created application from {freelancer1.username} to {job3.title[:40]}...")
        print(f"   Connects deducted: 4 | New balance: {wallet.balance}")
    else:
        print(f"ℹ️  Application already exists")
else:
    print(f"⚠️  {freelancer1.username} doesn't have enough connects to apply")

print("\n" + "="*50)
print("✨ Database seeded successfully!")
print("="*50)
print("\n📊 Summary:")
print(f"   Users created: {User.objects.count()}")
print(f"   Jobs posted: {Job.objects.count()}")
print(f"   Applications: {JobApplication.objects.count()}")
print(f"   Total connects in system: {sum([w.balance for w in ConnectWallet.objects.all()])}")

print("\n🔑 Login Credentials:")
print("   Admin: username='admin', password='admin123'")
print("   Employer: username='employer1', password='password123'")
print("   Freelancer 1: username='freelancer1', password='password123'")
print("   Freelancer 2: username='freelancer2', password='password123'")

print("\n🚀 Start the server with:")
print("   python manage.py runserver")
print("\n")
