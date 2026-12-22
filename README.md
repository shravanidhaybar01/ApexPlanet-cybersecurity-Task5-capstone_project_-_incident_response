🛡️ PhishGuard – Phishing Awareness Simulation Platform

Cybersecurity Capstone Project | Apex Planet Software Pvt. Ltd.

PhishGuard is a web-based phishing awareness simulation and incident response demonstration platform developed using Python and Flask.

The platform provides an educational environment to simulate phishing-related user interactions, record events, conduct cybersecurity awareness quizzes and review activity through an administrative dashboard.

🎯 Project Objectives

- Develop a phishing awareness simulation platform.
- Demonstrate controlled phishing-related exercises.
- Record simulated link clicks and phishing reports.
- Provide cybersecurity awareness training.
- Evaluate user awareness through quizzes.
- Monitor recorded activities through a dashboard.
- Demonstrate basic incident response procedures.

🧰 Technologies Used

Technology| Purpose
Python| Backend development
Flask| Web framework
HTML| Frontend structure
CSS| Styling
JavaScript| Frontend interaction
SQLite| Database
Flask-SQLAlchemy| Database integration
Flask-Login| Authentication
Flask-WTF| CSRF protection
Flask-Limiter| Rate limiting
Werkzeug| Password security
VS Code| Development environment

✨ Key Features

1. Admin Authentication

- Administrative login and logout.
- Password hashing.
- Session management.

2. Dashboard

- Simulation statistics.
- Simulated click statistics.
- Phishing report statistics.
- Quiz results.
- Recent activity.

3. Simulation Management

- Create educational phishing simulations.
- View available simulations.
- Manage simulation activities.

4. Phishing Awareness Exercise

- Controlled simulated phishing exercise.
- Records educational interactions.
- Supports suspicious activity reporting.
- Does not collect real passwords.

5. Security Awareness Training

- Educational phishing awareness content.
- Suspicious-link identification.
- Social engineering awareness.

6. Quiz Module

- Cybersecurity awareness questions.
- Quiz scoring.
- Result storage.

7. Reporting

- View recorded events.
- Review quiz results.
- Examine simulation-related activities.

🏗️ Project Architecture

Browser Interface → Flask Backend → SQLite Database → Dashboard and Reports

📂 Project Structure

PhishGuard/
├── app.py
├── requirements.txt
├── templates/
├── static/
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   ├── TESTING_REPORT.md
│   ├── INCIDENT_RESPONSE.md
│   └── screenshots/
├── README.md
├── .gitignore
└── LICENSE

⚙️ Installation and Setup

Prerequisites

- Python 3.x
- Visual Studio Code
- Git
- Web browser

Step 1: Clone the Repository

git clone https://github.com/YOUR_USERNAME/PhishGuard-Phishing-Awareness-Platform.git

Step 2: Navigate to Project Directory

cd PhishGuard-Phishing-Awareness-Platform

Step 3: Create Virtual Environment

python -m venv venv

Step 4: Activate Virtual Environment

Windows CMD:

venv\Scripts\activate

Step 5: Install Dependencies

pip install -r requirements.txt

Step 6: Run Application

python app.py

Open the local address displayed by Flask in your web browser.

🔐 Security Considerations

- Password hashing.
- CSRF protection.
- Rate limiting.
- Session management.
- Controlled educational simulations.
- No real credential collection.
- No unauthorized external targeting.

🚨 Incident Response Demonstration

The project demonstrates an incident-response workflow:

1. Detection of simulated suspicious activity.
2. Analysis of recorded events.
3. Containment of the educational simulation.
4. Removal or correction of suspicious simulation content.
5. Recovery and verification.
6. Post-incident documentation.

🧪 Testing

The application is evaluated through functional and basic security testing, including:

- Application startup.
- Authentication.
- Dashboard functionality.
- Simulation creation.
- Exercise interaction.
- Event recording.
- Phishing report submission.
- Quiz functionality.
- Reporting functionality.
- CSRF and rate-limiting checks.

See "docs/TESTING_REPORT.md" for the test cases and actual results.

📸 Screenshots

Application screenshots and testing evidence are available in:

"docs/screenshots/"

🔮 Future Enhancements

- ELK Stack integration.
- Advanced event analytics.
- Real-time monitoring.
- PDF report generation.
- Improved incident-response automation.
- Advanced phishing detection.

👩‍💻 Developer

Project: PhishGuard

Domain: Cyber Security

Internship Organization: Apex Planet Software Pvt. Ltd.

⚠️ Disclaimer

PhishGuard is developed strictly for cybersecurity education, awareness and authorized testing in a controlled environment.

It does not send real phishing emails or collect actual user credentials.

Do not use this project to target individuals or systems without authorization.

---

⭐ If you find this project useful, consider starring the repository!
