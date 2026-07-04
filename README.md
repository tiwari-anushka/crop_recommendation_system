# 🌾 Smart Crop Recommendation System

An AI-powered web application that helps farmers and agricultural specialists maximize their yield by recommending the most suitable crops. By analyzing soil composition and weather parameters, the system uses a Machine Learning model to provide instant, data-driven insights.

---

## 🚀 Key Features

### 👤 User Module
*   **Secure Authentication:** User signup, secure login, profile editing, password management, and session logout.
*   **AI Crop Recommendation:** Input soil and weather data to receive instant recommendations.
*   **Farm History:** View previous prediction records securely saved to your account.
*   **Data Export:** Download your personalized prediction history as a CSV file.

### ⚙️ Admin Module
*   **Secure Dashboard:** Centralized admin login and system status overview tracking active users and total predictions.
*   **Analytics & Visualizations:** View top-performing crops and 7-day prediction trends using interactive charts.
*   **User & Data Management:** Monitor active users and view all system-wide crop predictions.
*   **Advanced Data Controls:** Filter data tables, export system reports to CSV, and safely delete entries with verification prompts.

---

## 🛠️ Tech Stack

The platform is built using a modern, robust tech stack combining Python-based machine learning with a responsive front-end interface:

| Component | Technology Used |
| :--- | :--- |
| **Backend Framework** | Django (Python) |
| **Machine Learning** | scikit-learn (RandomForestClassifier) |
| **Database** | SQLite (Development) / PostgreSQL (Production) |
| **Frontend Styling** | Bootstrap 5 & FontAwesome Icons |
| **Data Visualization** | Chart.js |
| **Interactive Tables** | simple-datatables |
| **UI Alerts** | SweetAlert2 |

---

## 📊 How It Works

[ Input Parameters ] ➡️ [ ML Prediction Model ] ➡️ [ Output & History ]

1. **Enter Parameters:** Users input specific soil chemistry metrics: Nitrogen (N), Phosphorus (P), Potassium (K), alongside environmental factors like temperature, humidity, pH, and rainfall.
2. **ML Prediction:** The backend passes this data through a pre-trained Random Forest classification model to calculate the optimal crop.
3. **Save & Export:** The system logs the prediction securely against the user's profile for future reference and allows seamless CSV exporting.

---

## 💻 Getting Started

### Prerequisites
*   Python 3.10+
*   pip (Python package installer)

### Installation & Setup

1. **Clone the repository:**
   git clone https://github.com/your-username/crop-recommendation-system.git
   cd crop-recommendation-system

2. **Create and activate a virtual environment:**
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate

3. **Install the dependencies:**
   pip install -r requirements.txt

4. **Run migrations and start the server:**
   python manage.py migrate
   python manage.py runserver

> 💡 Tip: To access the Admin Module, you'll need to create a superuser by running "python manage.py createsuperuser" in your terminal.

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
