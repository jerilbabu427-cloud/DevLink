# DevLink – Developer Collaboration Platform

DevLink is a developer collaboration platform that helps developers connect with project owners and form teams around software projects.

Project owners can publish projects, define the developer roles and skills they need, and review applications. Developers can create profiles, showcase their skills, discover recruiting projects, and apply for specific roles.

## Core workflow

1. A user registers as a **Developer**, **Project Owner**, or **Both**.
2. Developers complete their developer profiles with skills, roles, availability, experience, and portfolio links.
3. Project owners complete an owner profile and publish a project with role-specific requirements.
4. Developers browse recruiting projects and apply to a specific project requirement.
5. Project owners review applications and accept or reject applicants.
6. Accepting an application creates a team membership. When every required role has reached its member limit, the project moves to `IN_PROGRESS`.

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | React, HTML, CSS |
| Backend | Python, Django |
| API | Django REST Framework |
| Authentication | JWT (Simple JWT) |
| Database | PostgreSQL |
| API testing | Postman |
| Version control | Git and GitHub |

## Repository structure

```text
DevLink/
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── profiles/
│   ├── projects/
│   ├── manage.py
│   └── .env                  # Local only; never commit
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
└── README.md
```

## Backend features

### Accounts and authentication

- Custom user model with `DEVELOPER`, `PROJECT_OWNER`, and `BOTH` roles.
- User registration and login.
- JWT access and refresh tokens.
- Authenticated current-user endpoint.

### Developer profiles

- Create and update a developer profile.
- Store biography, location, experience, availability, and professional links.
- Associate multiple skills and developer roles with a profile.
- Browse and filter the developer directory by role, skill, location, and availability.

### Project owner profiles

- Separate owner profile for individuals and companies/startups.
- Store full name, organization, biography, location, website, and professional links.
- Project creation requires a completed owner profile.

### Projects and requirements

- Create, retrieve, update, and delete projects (owner permissions apply to modifications).
- Define role-specific requirements, required skills, member counts, and descriptions.
- Project statuses: `DRAFT`, `RECRUITING`, `IN_PROGRESS`, `COMPLETED`, and `CANCELLED`.
- Draft and cancelled projects are hidden from other users in the project detail view; the owner can still view their own project.

### Applications and team formation

- Developers apply to a specific project requirement with an optional cover letter.
- A developer cannot apply to their own project or submit duplicate applications for the same requirement.
- Applications have `PENDING`, `ACCEPTED`, `REJECTED`, and `WITHDRAWN` statuses.
- Developers can view and withdraw their own pending applications.
- Project owners can view applicants for their projects and accept or reject pending applications.
- Accepting an application creates a `TeamMember` associated with the selected requirement.
- Project status is intended to move automatically to `IN_PROGRESS` when all required roles are full. Verify this behavior with the acceptance tests while developing.

### Reference data

- Skills and developer roles are stored as shared reference records.
- A management command seeds the initial options:

```bash
python manage.py seed_devlink_data
```

## API endpoints

All routes below are relative to `http://127.0.0.1:8000/api/`.

### Accounts

| Method | Endpoint | Description |
|---|---|---|
| POST | `accounts/register/` | Register an account |
| POST | `accounts/login/` | Login and obtain JWT tokens |
| POST | `accounts/token/refresh/` | Refresh an access token |
| GET | `accounts/me/` | Get the authenticated user's details |

### Profiles

| Method | Endpoint | Description |
|---|---|---|
| GET | `profiles/me/` | Retrieve the current developer profile |
| POST | `profiles/me/` | Create a developer profile |
| PATCH | `profiles/me/` | Update a developer profile |
| GET | `profiles/owner/` | Retrieve the current owner profile |
| POST | `profiles/owner/` | Create an owner profile |
| PATCH | `profiles/owner/` | Update an owner profile |
| GET | `profiles/skills/` | List available skills |
| GET | `profiles/roles/` | List available developer roles |
| GET | `profiles/developers/` | Browse the developer directory |

### Projects

| Method | Endpoint | Description |
|---|---|---|
| GET | `projects/` | List visible projects |
| POST | `projects/` | Create a project (owner profile required) |
| GET | `projects/<project_id>/` | Retrieve project details |
| PATCH | `projects/<project_id>/` | Update an owned project |
| DELETE | `projects/<project_id>/` | Delete an owned project |

### Applications

| Method | Endpoint | Description |
|---|---|---|
| POST | `projects/requirements/<requirement_id>/apply/` | Apply for a project role |
| GET | `projects/applications/me/` | List the current developer's applications |
| POST | `projects/applications/<application_id>/withdraw/` | Withdraw a pending application |
| GET | `projects/<project_id>/applications/` | Owner lists applications for a project |
| POST | `projects/applications/<application_id>/accept/` | Owner accepts an application |
| POST | `projects/applications/<application_id>/reject/` | Owner rejects an application |

Authenticated endpoints use the header:

```http
Authorization: Bearer <access_token>
```

Use the IDs returned by your own API responses; IDs in examples or test data are not fixed.

## Local development setup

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

### 2. Set up the backend environment

On Windows CMD:

```cmd
cd backend
python -m venv env
env\Scripts\activate
```

Install the backend packages used by the project:

```bash
pip install django djangorestframework djangorestframework-simplejwt psycopg[binary] django-cors-headers python-dotenv Pillow
```

### 3. Configure environment variables

Create `backend/.env` with the values for your local environment. Configure the Django secret key, database connection, and JWT signing key. Typical database variable names used by the project are:

```env
SECRET_KEY=replace-with-a-local-secret
DEBUG=True
DB_NAME=devlink_db
DB_USER=your-postgresql-username
DB_PASSWORD=your-postgresql-password
DB_HOST=localhost
DB_PORT=5432
JWT_SIGNING_KEY=replace-with-a-separate-local-secret
```

Use your own local credentials and secret values. Do not commit `.env` or share its contents.

### 4. Create and migrate the database

Create the PostgreSQL database configured above, then run:

```bash
python manage.py migrate
python manage.py seed_devlink_data
```

Create an administrator account if needed:

```bash
python manage.py createsuperuser
```

Start the Django development server:

```bash
python manage.py runserver
```

The backend is available at `http://127.0.0.1:8000/`.

### 5. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Use the URL printed by Vite in the terminal.

## Development roadmap

- [x] Django backend and PostgreSQL configuration
- [x] Custom user model and JWT authentication
- [x] Developer profile management
- [x] Skills and developer roles reference endpoints
- [x] Developer directory and filters
- [x] Project owner profile management
- [x] Project creation and role-specific requirements
- [x] Developer application submission, listing, and withdrawal APIs
- [x] Owner applicant-listing API
- [ ] Fully test owner acceptance/rejection and team-capacity behavior
- [ ] Verify automatic project transition to `IN_PROGRESS` when all requirements are full
- [ ] Smart matching in `projects/matching.py`
- [ ] Match percentages and ranked applicant results
- [ ] Team communication using Django Channels and WebSockets
- [ ] Notifications
- [ ] Developer feedback, contribution history, and reliability indicators

## Smart matching (planned)

The initial matching engine is planned as a transparent weighted score implemented in plain Python, without machine learning:

```text
score = 0.6 * (matched required skills / total required skills)
      + 0.2 * role match
      + 0.1 * availability score
      + 0.1 * min(years of experience / 3, 1)
```

Availability values are planned as `OPEN = 1`, `BUSY = 0.5`, and `UNAVAILABLE = 0`. The result will be displayed as a match percentage and used to rank applicants. Semantic matching may be considered later.

## Author

**Jerill Babu**  
GitHub: [jerilbabu427-cloud](https://github.com/jerilbabu427-cloud)

---

DevLink – Connect. Collaborate. Build.
