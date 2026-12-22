# PhishGuard - Technical Documentation

## 1. Overview

PhishGuard is a Flask-based educational phishing awareness simulation platform.

It combines web application development, database management, user awareness and basic security monitoring.

## 2. Application Components

### Backend
Python and Flask manage application routes and business logic.

### Frontend
HTML, CSS and JavaScript provide the application interface.

### Database
SQLite stores simulation, event and quiz information.

### Authentication
Flask-Login manages authentication and sessions.

### Security
Flask-WTF provides CSRF protection.
Flask-Limiter provides rate limiting.
Werkzeug provides password hashing utilities.

## 3. Main Application Modules

| Module | Description |
|---|---|
| Login | Administrative authentication |
| Dashboard | Displays application statistics |
| Simulations | Manages awareness simulations |
| Exercise | Demonstrates simulated phishing interactions |
| Training | Provides awareness education |
| Quiz | Evaluates cybersecurity knowledge |
| Reports | Displays recorded events and quiz results |

## 4. Database Design

The application uses the following logical database models:

### Simulation
Stores simulation information.

### Event
Stores recorded simulation-related events.

### QuizResult
Stores participant quiz results.

## 5. Application Workflow

1. Start the Flask application.
2. Open the application in a browser.
3. Authenticate as administrator.
4. Open the dashboard.
5. Create or access a simulation.
6. Conduct the controlled exercise.
7. Record simulated interactions.
8. Complete awareness training and quiz.
9. Review available reports.

## 6. Security Controls

- Password hashing.
- CSRF protection.
- Rate limiting.
- Session management.
- Controlled simulation environment.

## 7. Limitations

- No real phishing email delivery.
- No real credential collection.
- No enterprise SIEM integration.
- Incident response is demonstrated using application events and documented procedures.

## 8. Conclusion

PhishGuard demonstrates the integration of web technologies and cybersecurity awareness concepts in a controlled educational platform.
