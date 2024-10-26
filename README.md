git clone <your-repository-url>
cd <your-project-directory>
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
