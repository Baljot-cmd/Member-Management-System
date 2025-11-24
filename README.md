# Member Management System

A modern Django web application for managing member information with a mobile-friendly interface.

## Features

✨ **Member Management**
- Create, Read, Update, Delete (CRUD) member records
- View detailed member profiles
- Search and filter members
- Pagination support (10 members per page)

📱 **Responsive Design**
- Mobile-first approach
- Touch-friendly interface
- Works on all device sizes
- System fonts for optimal performance

🔐 **Secure**
- CSRF protection
- Form validation
- Email validation (Gmail only)
- User-friendly error messages

⚡ **Performance**
- Optimized database queries
- Fast page load times
- Smooth scrolling on mobile

## Tech Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite
- **Frontend**: HTML5, CSS3
- **Python**: 3.10+

## Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/member-management-system.git
cd member-management-system
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install django==5.2.8
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser (optional for admin panel)**
```bash
python manage.py createsuperuser
```

6. **Run development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Members list: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin

## Usage

### Managing Members

- **View All Members**: Click "Members List" to see paginated list
- **Add Member**: Click "+ Add New Member" button
- **View Details**: Click "View" button in the table
- **Update Member**: Click "Update" button
- **Delete Member**: Click "Delete" button

### Quick Links

Use the scrollable "Quick Links" section to quickly access any member's details.

## Project Structure

```
member-management-system/
├── prep1/                 # Project settings
│   ├── settings.py       # Django configuration
│   ├── urls.py           # Main URL routing
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── prepapp/              # Main application
│   ├── models.py         # Data models
│   ├── views.py          # View logic
│   ├── forms.py          # Form definitions
│   ├── urls.py           # App URL routing
│   └── migrations/       # Database migrations
├── templates/            # HTML templates
│   ├── index.html        # Members list
│   ├── create.html       # Add member form
│   ├── update.html       # Edit member form
│   ├── delete.html       # Delete confirmation
│   ├── prep.html         # Member details
│   └── success.html      # Success message
├── manage.py             # Django management script
└── db.sqlite3            # SQLite database
```

## Features in Detail

### Email Validation
Members must have a Gmail email address (ends with @gmail.com)

### Responsive Pagination
- Shows 10 members per page
- Easy navigation between pages
- Works seamlessly on mobile

### Mobile Optimization
- Touch-friendly buttons (44px+ touch targets)
- Optimized font sizes (16px minimum)
- Smooth scrolling
- Responsive tables

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Development

### Run Tests
```bash
python manage.py test
```

### Check Django Configuration
```bash
python manage.py check
```

### Create Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- User authentication and permissions
- Search functionality
- Export members to CSV/PDF
- Bulk import from Excel
- Member statistics dashboard
- Email notifications
- Two-factor authentication

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created with ❤️ for member management
