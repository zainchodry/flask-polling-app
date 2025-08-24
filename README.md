
# Flask Polling & Survey System

## Overview

This project is a web-based polling and survey application built using Python's Flask framework.
It allows users to create polls, vote on them, and view real-time results. The system includes user authentication, role-based access control, and an admin dashboard for managing polls and users.

## Features

- User authentication (register, login, logout)
- Create polls with multiple options
- Vote on active polls
- View poll results in real-time
- Admin dashboard for managing polls and users

## Technologies Used

- Python 3.x
- Flask
- Flask-SQLAlchemy
- Flask-WTF
- Flask-Login
- Bootstrap 5
- SQLite (for development)

## Installation

### Prerequisites

Ensure you have Python 3.x installed. You can check your Python version by running:

```bash
python --version
```

### Clone the Repository

```bash
git clone https://github.com/zainchodry/flask-polling-app.git
cd flask-polling-app
```

### Set Up a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure the Database

```bash
flask db init
flask db migrate
flask db upgrade
```

### Run the Application

```bash
flask run
```

The application will be accessible at `http://127.0.0.1:5000/`.