Blog REST API using Django & Django REST Framework

A robust and scalable RESTful API built with Python, Django, and Django REST Framework (DRF). This backend service supports full CRUD operations for blog posts along with custom permissions, filtering, and data serialization.

Features

• Full CRUD Operations: Create, retrieve, update, and delete blog posts via clean RESTful endpoints.
• Data Serialization: Uses DRF Serializers (serializers.py) to validate input and convert complex Django models into JSON responses.
• Custom Permissions: Implements access control (permissions.py) to restrict unauthorized modifications.
• Search & Filtering: Supports querying and filtering blog content efficiently (filters.py).
• Admin Dashboard: Integrated Django Admin panel for easy backend content management.

Technologies Used

• Language: Python 3
• Web Framework: Django
• API Framework: Django REST Framework (DRF)
• Database: SQLite (Development)

Project Structure

Show Code

How to Run Locally

1. Clone the repository:bash
git clone https://github.com/unijamuddin-ansari/Django-REST-API.git
cd Django-REST-API
Use code with caution.
2. Create and activate a virtual environment:bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
Use code with caution.
3. Install dependencies:bash
pip install django djangorestframework
Use code with caution.
4. Apply database migrations:bash
python manage.py makemigrations
python manage.py migrate
Use code with caution.
5. Run the development server:bash
python manage.py runserver
Use code with caution.
The API will be accessible at http://127.0.0.1:8000/.
