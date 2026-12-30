# Daybook · Private task board

**[Open the live app](https://div68143.github.io/DjangoProject/)**

## Public edition

The live version uses [web](web/) on GitHub Pages and a [shared data service](service/) with persistent storage. It opens a new workspace automatically. Use **Workspace** to copy the private key for use on another device. Keep it confidential. Use test data only.

## Local Python edition

The original Python application below runs independently with local accounts and its own database. Local and online data are separate.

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
