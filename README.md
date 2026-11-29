# DevLink – Developer Collaboration Platform

**DevLink** is a developer collaboration platform designed to connect developers and project owners, helping them find suitable teammates and build projects together.

The platform allows project owners to publish their project ideas, specify required developer roles and technical skills, and receive requests from developers interested in joining their teams.

Developers can create profiles, showcase their skills, explore projects, and collaborate with other developers.

## 🎯 Project Objectives

- Connect developers with suitable project opportunities.
- Help project owners find team members based on technical skills and roles.
- Encourage collaboration and practical project development.
- Provide a platform for developers to gain experience by working on real-world projects.

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, HTML, CSS |
| Backend | Python, Django, Django REST Framework |
| Database | PostgreSQL |
| API Communication | REST API |

## 🚀 Core Modules

### 1. User Authentication
- User registration and login.
- Authentication and account management.
- Separate developer and project-owner profiles.

### 2. Developer Profiles
- Create and manage developer profiles.
- Add technical skills and developer roles.
- Showcase personal and professional information.

### 3. Project Owner Management
- Create project-owner profiles.
- Manage project-owner information.
- Allow project owners to publish project opportunities.

### 4. Project Management
- Create and manage projects.
- Add project descriptions and requirements.
- Specify required technical skills and developer roles.
- Define team requirements.

### 5. Team Collaboration
- Allow developers to request participation in projects.
- Enable project owners to review developer requests.
- Build project teams based on required skills and roles.

## 📌 Current Development Status

DevLink is currently under active development.

The initial backend structure has been established using Django REST Framework, with separate applications for:

- `accounts` – User account management.
- `profiles` – Developer and project-owner profiles.
- `projects` – Project management functionality.

The React frontend structure has also been initialized.

Additional functionality is being developed and integrated progressively.

## 🔮 Planned Enhancements

- Skill-based developer matching using weighted scoring.
- Real-time project chat using Django Channels and WebSockets.
- Notifications for project requests and team updates.
- Developer feedback and contribution history.
- Reliability indicators to improve collaboration and accountability.
- Improved team management and collaboration features.

## 📂 Project Structure

```text
DevLink/
│
├── backend/
│   ├── accounts/
│   ├── profiles/
│   ├── projects/
│   ├── config/
│   └── manage.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   └── package.json
│
├── docs/
│
└── README.md
```

## ⚙️ Project Setup

### Backend

```bash
cd backend

python -m venv env
```

Activate the virtual environment on Windows:

```bash
env\Scripts\activate
```

Install the backend dependencies listed in your project's dependency file, configure the environment variables and PostgreSQL database, and then run:

```bash
python manage.py migrate
python manage.py runserver
```

### Frontend

Open another terminal:

```bash
cd frontend

npm install
npm run dev
```

## 👨‍💻 Project Status

**Status:** In Progress 🚧

DevLink is being developed as a full-stack developer collaboration platform, with additional modules and advanced features planned for future implementation.