# 🌙 NOCTURNE — A Django Blogging Platform

\<p align="center">
&#x20; \<strong>Where thoughts find their space.\</strong>
&#x20; \<br />
&#x20; A modern, dark-themed blogging platform built with Django.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)" alt="Python" />
&#x20; \<img src="[https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white](https://img.shields.io/badge/Django-5.2-092E20?logo=django\&logoColor=white)" alt="Django" />
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite\&logoColor=white)" alt="SQLite" />
&#x20; \<img src="[https://img.shields.io/badge/Status-In%20Development-9B8AC4](https://img.shields.io/badge/Status-In%20Development-9B8AC4)" alt="Status" />
\</p>

---

## ✨ About the Project

**NOCTURNE** is a full-stack blogging web application developed using the Django framework.

Designed with a dark, elegant aesthetic, the platform provides a space where users can create, publish, discover, and interact with blog posts.

The project focuses on implementing core web development concepts such as authentication, database relationships, CRUD operations, form handling, and dynamic template rendering.

This project is being developed as a hands-on journey into backend development and full-stack web engineering.

## 🖤 Features

- **User Authentication** — User registration, login, and logout.
- **Create Blog Posts** — Authenticated users can write and publish articles.
- **Post Management** — Authors can edit and delete their own posts.
- **Categories** — Organize articles into different categories.
- **Comments** — Readers can interact with published articles.
- **Search** — Find articles by title or content.
- **Pagination** — Browse posts across multiple pages.
- **Django Admin** — Manage posts, categories, and comments.
- **Responsive Interface** — Bootstrap-based layout with a dark editorial visual style.

## 🛠️ Tech Stack

| Technology       | Purpose                         |
| ---------------- | ------------------------------- |
| Python           | Backend programming             |
| Django 5.2       | Web framework                   |
| SQLite           | Database                        |
| HTML5            | Page structure                  |
| CSS3             | Styling and visual design       |
| Bootstrap 5      | Responsive UI components        |
| Django Templates | Dynamic page rendering          |
| python-dotenv    | Environment variable management |
| Git & GitHub     | Version control                 |

## 📂 Project Structure

```text
nocturne-blog/
│
├── blog/
│   ├── migrations/
│   ├── templates/
│   │   ├── blog/
│   │   │   ├── partials/
│   │   │   ├── base.html
│   │   │   ├── post_list.html
│   │   │   ├── post_detail.html
│   │   │   ├── post_form.html
│   │   │   └── post_confirm_delete.html
│   │   │
│   │   └── registration/
│   │       ├── login.html
│   │       └── signup.html
│   │
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Getting Started

Follow these instructions to run NOCTURNE locally.

### 1. Clone the repository

```bash
git clone https://github.com/suvaniwaghmare085-droid/nocturne-blog.git
```

### 2. Navigate to the project directory

```bash
cd nocturne-blog
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root (the same folder as `manage.py`).

Add:

```env
DJANGO_SECRET_KEY=your_generated_secret_key
```

Generate a secure key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Paste the generated key into your `.env` file.

**Important:** Never upload your `.env` file or expose your Django secret key publicly.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser:

[**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

To access Django Admin:

[**http://127.0.0.1:8000/admin/**](http://127.0.0.1:8000/admin/)

## 🔐 Security Notes

- Secret keys are loaded from environment variables.
- Environment files and local databases are excluded through `.gitignore`.
- Django authentication protects post creation and management views.
- Authors can modify or delete only their own posts.

## 🚀 Future Improvements

NOCTURNE is an evolving project. Planned improvements include:

- [ ] Advanced dark-themed UI and animations.
- [ ] User profile pages and profile editing.
- [ ] Rich-text blog editor.
- [ ] Featured images and image uploads.
- [ ] Improved comment moderation.
- [ ] Like and bookmark functionality.
- [ ] User dashboards.
- [ ] Automated testing and expanded test coverage.
- [ ] Production deployment and PostgreSQL integration.

## 🎯 Learning Outcomes

Through this project, I am exploring and practising:

- Django project architecture and application structure.
- Model relationships and database migrations.
- Authentication and authorization.
- Django forms and form validation.
- CRUD operations.
- URL routing and dynamic views.
- Template inheritance and reusable components.
- Git and GitHub workflows.

## 👩‍💻 Developer

**Suvani Waghmare**

B.Tech CSE — Data Science & Machine Learning

- GitHub: [@suvaniwaghmare085-droid](https://github.com/suvaniwaghmare085-droid)
- LinkedIn: [Suvani Waghmare](https://www.linkedin.com/in/suvani-waghmare/)

---

\<p align="center">   \<strong>NOCTURNE 🌙\</strong>   \<br />   \<i>Every thought deserves a place to exist.\</i> \</p>
