# 🇪🇹 Habesha SRA - Ethiopian Freelance Marketplace

**Ethiopia's Premier Freelance Platform with Connect-Based Economy**

A complete Django-based marketplace connecting Ethiopian freelancers with employers, featuring a unique connect-based application system.

---

## 🚀 Features

### 💰 Connect Economy System
- **1 Connect = 5 ETB** - Transparent pricing model
- **10 Free Connects** - New users get welcome bonus automatically
- **Tiered Job Applications**:
  - Entry Level: 4 connects (20 ETB value)
  - Standard Level: 10 connects (50 ETB value)  
  - Premium Level: 16 connects (80 ETB value)
- **Transaction History** - Full audit trail of all connect movements
- **Referral System** - Earn 5 connects per successful referral

### 👥 Dual Role System
- **Freelancers**: Browse jobs, apply with connects, track applications
- **Employers**: Post jobs, receive applications, manage hiring

### 💼 Job Management
- Multi-tier job posting (Entry/Standard/Premium)
- Category-based job organization
- Budget and timeline tracking
- View count and application metrics
- Job status tracking (Open/In Progress/Completed/Cancelled)

### 📝 Application System
- Cover letter and proposal submission
- Connect deduction with atomic transactions
- Duplicate application prevention
- Application status tracking
- Employer notes and feedback

### 🎨 Complete UI
- Responsive design for all devices
- Separate dashboards for freelancers and employers
- Job listing with search and filters
- Wallet page with transaction history
- Ethiopian flag branding 🇪🇹

### 🔒 Security & Validation
- Custom User authentication
- Role-based permissions
- Transaction atomicity (prevents race conditions)
- Comprehensive form validation
- CSRF protection

---

## 🛠 Tech Stack

- **Backend**: Django 5.2.14
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Python**: 3.11.15
- **Frontend**: Django Templates with inline CSS
- **Admin**: Django Admin Panel (customized)

---

## 📦 Installation

### Prerequisites
- Python 3.11+
- pip

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/AntipasG/habeshasra.git
cd habeshasra
```

2. **Create virtual environment**
```bash
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install django pillow
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser**
```bash
python manage.py createsuperuser
```

6. **Load sample data (optional)**
```bash
python seed_data.py
```

7. **Run development server**
```bash
python manage.py runserver
```

8. **Access the platform**
- Marketplace: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin/

---

## 🧪 Test Accounts

After running `seed_data.py`, these accounts are available:

| Username | Password | Role | Connects |
|----------|----------|------|----------|
| admin | admin123 | Admin | 10 |
| employer1 | password123 | Employer | 10 |
| freelancer1 | password123 | Freelancer | 6 |
| freelancer2 | password123 | Freelancer | 10 |

**Sample Data Includes**:
- 5 jobs across different categories and tiers
- 1 sample application with connect deduction
- Transaction history for all users

---

## 📊 Database Schema

### Core Models

**User** (Custom User Model)
- Role system (freelancer/employer)
- Profile information
- Verification status

**ConnectWallet**
- Balance tracking
- Total earned/purchased/spent
- User relationship (One-to-One)

**ConnectTransaction**
- Transaction type (signup bonus, purchase, job application, refund)
- Amount and balance tracking
- Job reference (if applicable)

**Job**
- Title, description, budget
- Level (entry/standard/premium)
- Status tracking
- View and application counts

**JobApplication**
- Freelancer proposal
- Connect deduction record
- Status tracking (pending/accepted/rejected)
- Unique constraint (prevents duplicates)

**ReferralCode & Referral**
- Unique referral codes per user
- Referral tracking and rewards

---

## 🎯 User Flows

### Freelancer Flow
1. Sign up → Get 10 free connects
2. Browse jobs by tier/category
3. View job details and application cost
4. Submit application (if enough connects)
5. Connects deducted automatically
6. Track applications in dashboard

### Employer Flow
1. Sign up → Get 10 free connects
2. Post job through admin panel
3. Set tier (entry/standard/premium)
4. Receive applications
5. Review proposals and hire

### Connect Management
1. View balance in wallet
2. See transaction history
3. Purchase more connects (coming soon)
4. Earn through referrals

---

## 🔐 Security Features

- **Atomic Transactions**: Connect deduction and application creation happen together
- **Duplicate Prevention**: Database constraints prevent multiple applications
- **Role Validation**: Only freelancers can apply, only employers can post
- **Balance Checks**: System validates sufficient connects before application
- **CSRF Protection**: All forms protected against cross-site attacks

---

## 📱 Future Enhancements

### Phase 1 (Immediate)
- [ ] Payment integration (Telebirr, CBE Birr)
- [ ] Connect purchase packages
- [ ] Email notifications
- [ ] Advanced job search and filters

### Phase 2 (Short-term)
- [ ] Freelancer portfolio system
- [ ] Skill verification
- [ ] Rating and review system
- [ ] Contract management
- [ ] Milestone-based payments

### Phase 3 (Long-term)
- [ ] Mobile app (Flutter/React Native)
- [ ] Real-time chat system
- [ ] Dispute resolution
- [ ] Analytics dashboard
- [ ] API for third-party integrations

---

## 🏗 Project Structure

```
habeshasra/
├── habeshasra/           # Project settings
│   ├── settings.py       # Configuration
│   ├── urls.py          # Main URL routing
│   └── wsgi.py          # WSGI config
├── users/               # User and wallet system
│   ├── models.py        # User, Wallet, Transaction, Referral
│   ├── admin.py         # Admin customization
│   ├── signals.py       # Auto-create wallet on signup
│   └── apps.py          # App config
├── jobs/                # Job and application system
│   ├── models.py        # Job, JobApplication, SavedJob
│   └── admin.py         # Job management
├── marketplace/         # Main marketplace views
│   ├── views.py         # All marketplace logic
│   ├── urls.py          # URL routing
│   └── templates/       # Frontend templates
│       ├── base.html
│       └── marketplace/
│           ├── job_list.html
│           ├── job_detail.html
│           ├── my_applications.html
│           ├── wallet.html
│           ├── dashboard_freelancer.html
│           └── dashboard_employer.html
├── profiles/            # User profiles (future)
├── verification/        # Verification system (future)
├── manage.py           # Django management
├── seed_data.py        # Sample data loader
└── README.md           # This file
```

---

## 🧑‍💻 Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Accessing Django Shell
```bash
python manage.py shell
```

### Admin Panel Customization
All models are registered with custom admin interfaces in their respective `admin.py` files.

---

## 📝 API Endpoints

### Marketplace URLs
- `/` - Job listing page
- `/job/<id>/` - Job detail page
- `/job/<id>/apply/` - Apply to job (POST)
- `/my-applications/` - Freelancer applications
- `/wallet/` - Wallet and transactions
- `/dashboard/` - Role-based dashboard

### Admin URLs
- `/admin/` - Django admin panel
- `/admin/users/user/` - User management
- `/admin/jobs/job/` - Job management
- `/admin/jobs/jobapplication/` - Application management

---

## 🤝 Contributing

This is a demonstration project for the Ethiopian freelance marketplace. Contributions are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available for educational purposes.

---

## 👨‍💼 Contact

For questions or support, please open an issue on GitHub.

---

## 🙏 Acknowledgments

Built with ❤️ for the Ethiopian tech community

**Made in Ethiopia 🇪🇹**
