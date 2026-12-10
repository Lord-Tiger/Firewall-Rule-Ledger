# Firewall-Rule-Ledger - Summary Statement

Decided to do this specific web application as the deliverable because a big part of my job is to design and manage security policies, such as firewall policies. A lot of times we get requests with incomplete information, such as a source IP, destination IP but no specified services or applications, no description of the connection or its purpose and so on.
This application allows a requester (such as a system admin or an app owner) to submit a firewall rule request for review before implementation. The form has all the fields in place to make a proper request, the request can’t be completed without the required information, if the request comes complete the first time, there’s limited back and forth, limits delays and allows projects to proceed with less friction. 

This application features users and assigned roles:
- Requester
- Admin/Reviewer (implementer/approver/user manager)
- auditor (log viewer for compliance)

This application is based on Django, and I have used the dogapi lab as a guide for this application. It also allows for each rule request to be tracked, logged and audited. The requester can track his/her request, each request would have status attached to it such as:
- Submitted
- Under Review
- Requester Action Required
- Approved
- Rejected

# Installation & Getting Started
# Prerequisites:
- [Git / Github for Desktop](https://github.com/apps/desktop)
- [Python 3](https://www.python.org/downloads/)

# Installation & Getting Started - Option 1 (Django only):

1. Clone the repository:

Once the GitHub Desktop app has been installed, launch it then go to:
File >> Clone repository... >> URL >> https://github.com/Lord-Tiger/Firewall-Rule-Ledger.git (As the URL) >> Choose a Local path on your machine >> Clone
```bash
cd <The path where you cloned the repo to>
```
2. Install Django and the other dependencies:
```bash
pip install -r requirements.txt
```
3. Create the database tables:
```bash
python manage.py migrate
```
4. Start the server:
```bash
python manage.py runserver
```
5. Open http://127.0.0.1:8000/api/requests/ in a browser or Postman.

# Installation & Getting Started - Option 2 (Docker):

As a prerequisite for this option, you need to install docker first: https://www.docker.com/products/docker-desktop/

1. Clone the repository:

Once the GitHub Desktop app has been installed, launch it then go to:
File >> Clone repository... >> URL >> https://github.com/Lord-Tiger/Firewall-Rule-Ledger.git (As the URL) >> Choose a Local path on your machine >> Clone

```bash
cd <The path where you cloned the repo to>
```
2. Build and start the app:
```bash
docker compose up --build
```
3. Open http://localhost:8000/ in your browser.

4. In a second terminal window, create an admin account with this command:
```bash
docker compose exec app python manage.py createsuperuser
```
5. Sign in at http://localhost:8000/admin/ and create the "Auditor" and also "Requester" group (spelled exactly like that) and create any number of test users as requesters. Add the auditor user to the "Auditor" group and the others to "Requester".

# Note(s): 
- For the Docker option, If the 'docker compose' command isn't recognized, make sure the Docker Desktop app is running first.
- The password for all the existing test accounts including auditor and admin is: q9slprkpd13tGMoWMOfJ$

# AI use:
- Helped me in changing text format to md format since I wrote the text for the installation stories, mockups etc. on my local machine in a Word document (Word formatting such as bold, bullet points, etc.).
- I wanted to create a nice landing page, I used AI to help me create a nice template with a login box and overall information. I gave it all the information on what my app does and asked it to help me implement into Django since it was difficult for me to get it to work using Django templates, and how it processed templates. Thought I can just create a home.html page in the app folder and reference it in the other main files.
- I used the template created for the home.html using AI help to create other pages such as the reviews page for admin requests queue as well as the logs page. It also helped me with the proper placements of said templates since I didn't know where django was programmed to read those by default.
- Used to help me debug various issues I had when I tested, I had issues with things I didn't realize I didn't reference, for instance, every new page needed to have entries in views and urls, whenever I did a typo or forgot to reference something the app would fail, AI helped me identify the cause much faster than I would've if I did so manually or I could've just gotten stuck.

# Citation(s):
https://pydevtools.com/handbook/reference/requirements/ (For the requirements.txt use)
https://docs.djangoproject.com/en/6.1/topics/auth/default/ (To understand the auhtentication workflows)
