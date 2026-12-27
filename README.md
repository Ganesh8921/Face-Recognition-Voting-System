# VoteSecure – Face Recognition-Based Smart Voting System

VoteSecure is an academic web-application prototype that demonstrates voter registration, face-based verification, voting, and election-result management using Python, Flask, SQLite, and OpenCV.

> **Important:** This is an educational prototype, not a certified or independently audited election system. Do not use it for real public elections or store real voter biometric data without appropriate legal, privacy, security, and accessibility review.

## Project team

- **Primary maintainer:** [Ganesh Narsing Irbatanwad](https://github.com/Ganesh8921)
- **Contributor / co-developer:** Laxman Balu More

The project was developed collaboratively. The maintainer designation describes responsibility for this repository; it does not imply sole authorship of the underlying collaborative work.

## Features

- Administrator authentication
- Voter registration and management
- Face detection and face-feature comparison
- Duplicate-face checks during registration
- One-person-one-vote workflow
- Voting receipt and election-result views

## Technology stack

| Area | Technology |
|---|---|
| Language | Python |
| Web framework | Flask |
| Database | SQLite |
| Computer vision | OpenCV |
| Face detection | YuNet ONNX model |
| Face recognition | SFace ONNX model |
| Frontend | HTML and CSS |

## Repository structure

```text
VoteSecure-Face-Voting-System/
├── app.py
├── database.py
├── face_auth.py
├── face_matcher.py
├── requirements.txt
├── .env.example
├── .gitignore
├── models/
│   ├── face_detection_yunet_2023mar.onnx
│   └── face_recognition_sface_2021dec.onnx
├── templates/
│   ├── admin_dashboard.html
│   ├── admin_login.html
│   ├── login.html
│   ├── manage_voters.html
│   ├── receipt.html
│   ├── register.html
│   ├── results.html
│   ├── vote.html
│   └── voter_details.html
└── static/                 # Created by the app for runtime files
    └── faces/              # Local voter images; ignored by Git
```

## Requirements

- Python 3.10 or newer
- A webcam for face capture and verification
- Windows, macOS, or Linux with OpenCV camera support

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ganesh8921/VoteSecure-Face-Voting-System.git
cd VoteSecure-Face-Voting-System
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Use `.env.example` as a reference for the required variable names. The application reads values from the process environment; it does not automatically load a `.env` file. Set the variables directly in your terminal as shown below, or add and configure a dotenv loader yourself.

**PowerShell:**

```powershell
$env:ADMIN_USERNAME = "admin"
$env:ADMIN_PASSWORD = "replace_with_a_strong_password"
$env:FLASK_SECRET_KEY = "replace_with_a_long_random_secret"
```

Generate a unique random Flask secret key. Never commit `.env`, real passwords, secret keys, database files, or voter photographs.

### 5. Run the application

```bash
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.

## Data and privacy

The application creates its SQLite database and runtime face-image directory locally. These runtime data files are excluded from version control. Use only synthetic or consenting test data during development. Face images and biometric features are sensitive personal data; protect them and delete them when no longer needed.

## Notes

- The screenshots from the downloaded archive were not included in this cleaned copy because they displayed the original developer's account details. Add fresh screenshots only after reviewing them for personal information.
- The ONNX model files are retained because the application expects them at the paths shown above. Review and comply with the original model authors' licenses and attribution requirements before redistribution.
- No project-wide `LICENSE` file has been added. The collaborators should agree on the project's license before one is selected.
- This cleanup preserves the final active application implementation while removing obsolete commented-out historical versions from the Python files. Runtime behavior has not been fully tested on a machine with a webcam and configured credentials.
