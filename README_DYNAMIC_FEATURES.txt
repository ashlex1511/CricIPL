cricIPL - Dynamic Player Management Update

Added features on each team detail page:
- Add a player using an on-page form (name, role, nationality, jersey number, optional photo upload).
- Edit existing player details and optionally upload a replacement photo.
- Delete a player with a confirmation prompt.
- Search players by name and filter by playing role.
- Uploaded player images are saved in static/images/players/ and the image path is stored in MySQL.

Setup notes:
1. Install Python and MySQL.
2. Create the MySQL database named cricipl_db if it does not already exist.
3. Open the project folder in VS Code and create/activate a virtual environment:
   python -m venv venv
   .\venv\Scripts\Activate.ps1
4. Install dependencies:
   pip install -r requirements.txt
5. Set your local MySQL password in the DB_PASSWORD environment variable before starting Django.
   Example PowerShell (current terminal only):
   $env:DB_PASSWORD="your_mysql_password"
6. Run migrations and start the server:
   python manage.py migrate
   python manage.py runserver
7. Open http://127.0.0.1:8000/ and open any team page. The Add New Player form is above the player cards.

Important:
- Existing database records remain in your MySQL database; the ZIP does not include your live MySQL database.
- Existing team/player images are included in static/images/.
- The database password has intentionally been removed from settings.py. Set DB_PASSWORD locally; do not put your real password in a shared ZIP.
- New photo uploads accept PNG, JPG/JPEG, or WEBP up to 5 MB.
