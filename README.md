# DevLink – Developer Collaboration Platform

DevLink is a full-stack developer collaboration platform that helps developers connect with project owners and build teams for software projects.

Project owners can publish projects, define the developer roles and skills they need, and find suitable team members. Developers can create professional profiles, showcase their skills, discover projects, and apply for specific roles.

The goal of DevLink is to make it easier for developers to find collaborators and turn project ideas into reality.

## Key Features

### User Authentication
- User registration and login.
- JWT-based authentication.
- Role-based accounts:
  - Developer
  - Project Owner
  - Both

### Developer Profiles
- Create and update developer profiles.
- Add biography, location, experience, and portfolio links.
- Select skills and developer roles.
- Set availability status.
- Browse and filter developers by role, skill, location, and availability.

### Project Owner Profiles
- Separate profiles for project owners.
- Support for individual project owners and companies/startups.
- Add organization details, biography, location, and professional links.

### Project Management
- Create projects with descriptions and deadlines.
- Define required developer roles for each project.
- Specify required skills and number of members for each role.
- View project details.
- Update and delete owned projects.
- Manage project visibility through project statuses.

### Developer Applications
- Planned: Developers can apply for specific roles within a project.
- Planned: Project owners can review, accept, or reject applications.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Markup | HTML |
| Styling | CSS |
| Backend | Python, Django |
| REST API | Django REST Framework |
| Authentication | JWT |
| Database | PostgreSQL |
| API Testing | Postman |
| Version Control | Git and GitHub |

## Project Structure

```text
DevLink/
│
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── profiles/
│   ├── projects/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

## Backend API Endpoints

All endpoints are prefixed with `/api/`.

### Accounts

| Method | Endpoint | Description |
|---|---|---|
| POST | `/accounts/register/` | Register a user |
| POST | `/accounts/login/` | Login and obtain JWT tokens |
| POST | `/accounts/token/refresh/` | Refresh access token |
| GET | `/accounts/me/` | Retrieve authenticated user |

### Profiles

| Method | Endpoint | Description |
|---|---|---|
| GET | `/profiles/me/` | Retrieve own developer profile |
| POST | `/profiles/me/` | Create developer profile |
| PATCH | `/profiles/me/` | Update developer profile |
| GET | `/profiles/owner/` | Retrieve owner profile |
| POST | `/profiles/owner/` | Create owner profile |
| PATCH | `/profiles/owner/` | Update owner profile |
| GET | `/profiles/skills/` | List available skills |
| GET | `/profiles/roles/` | List available developer roles |
| GET | `/profiles/developers/` | Browse developer directory |

### Projects

| Method | Endpoint | Description |
|---|---|---|
| GET | `/projects/` | List visible projects |
| POST | `/projects/` | Create a project |
| GET | `/projects/<id>/` | Retrieve project details |
| PATCH | `/projects/<id>/` | Update an owned project |
| DELETE | `/projects/<id>/` | Delete an owned project |

Authenticated endpoints require a JWT access token in the Authorization header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Getting Started

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/jerilbabu427-cloud/DevLink.git
cd DevLink
```

### 2. Set up the backend

```bash
cd backend
python -m venv env
```

Activate the virtual environment on Windows:

```cmd
env\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the backend directory and configure your local PostgreSQL database credentials and Django secret settings.

Do not commit your `.env` file or expose passwords, secret keys, or JWT signing keys.

### 4. Set up the database

Create a PostgreSQL database for DevLink and configure the database connection in Django settings.

Run migrations:

```bash
python manage.py migrate
```

Populate the initial skills and developer roles:

```bash
python manage.py seed_devlink_data
```

Create an admin account:

```bash
python manage.py createsuperuser
```

Start the backend:

```bash
python manage.py runserver
```

Backend runs at:

`http://127.0.0.1:8000/`

### 5. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The Vite development server will display the frontend URL in the terminal.

## Current Development Status

- [x] Django backend setup
- [x] PostgreSQL integration
- [x] Custom user model and role-based accounts
- [x] JWT authentication
- [x] Developer profile management
- [x] Skills and developer roles
- [x] Developer directory and filtering
- [x] Project owner profile management
- [x] Project creation and management APIs
- [x] Initial skills and roles seed command
- [ ] Developer applications for specific project roles
- [ ] Application review and management
- [ ] Team formation and member management
- [ ] Real-time project chat using Django Channels and WebSockets
- [ ] Notifications
- [ ] Developer feedback and contribution history
- [ ] Skill-based developer matching

## Future Enhancements

- Weighted skill matching to recommend suitable developers.
- Real-time communication between project team members.
- Notifications for applications and project updates.
- Developer feedback and contribution tracking.
- Reliability indicators to encourage accountability and collaboration.

## Author

**Jerill Babu**

GitHub: https://github.com/jerilbabu427-cloud

---

DevLink – Connect. Collaborate. Build.