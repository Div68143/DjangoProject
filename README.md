# Daybook · Private task board

A Django task manager with registration, sign-in, personal deadlines, notes, search and task completion. Each query is scoped to the signed-in account.

## Try it

Use Python 3.12 and a virtual environment in this directory.

~~~sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
~~~

Open [Daybook](http://127.0.0.1:8000/), register and sign in. Save a task, set yesterday's deadline to see the overdue state, then complete it. Search by title or edit and reopen a task.

## Data

The app uses a fresh board.sqlite3 and generated .local-key. It ignores the original example database. Tests cover registration, sign-in, completion, and cross-account isolation. Dates use Indian Standard Time.

Local development mode is enabled by default. Before public hosting set DJANGO_DEBUG=0, supply DJANGO_SECRET_KEY, configure hosts and static files, and run the Django deployment checks. Use a production server and HTTPS.
