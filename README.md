# Anjali Sharma portfolio

Needs Python 3.12+.

    python -m venv venv
    venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env         # macOS/Linux: cp. Skip if .env exists
    python manage.py migrate
    python manage.py test
    python manage.py runserver

Set a SECRET_KEY in .env. For MySQL set DB_ENGINE=mysql and DB_PASSWORD, and create the database first.
On Ubuntu, mysqlclient first needs: sudo apt install pkg-config default-libmysqlclient-dev build-essential

Photo: app/static/images/profile.jpg (then restart the server).
