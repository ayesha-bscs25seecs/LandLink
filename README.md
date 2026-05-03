# LandLink

LandLink is a smart real estate matching platform that connects buyers with suitable properties through automated matching based on property type, location, and price range. It streamlines property discovery for buyers while helping agents identify relevant clients faster.

---

## Problem Statement

Traditional real estate platforms require buyers to manually browse through large numbers of listings, making property searching time-consuming and inefficient. Agents also face difficulty identifying the most suitable buyers for their listed properties.

LandLink addresses this by automating the matching process between buyers and properties, reducing search time and improving efficiency for both parties.

---

## Features

* Buyer and Agent Authentication
* Property Listing Management
* Buyer Requirement Submission
* Automated Property Matching System
* Agent Match Dashboard
* Real-Time Messaging Between Buyers and Agents
* Responsive User Interface

---

## Matching Criteria

LandLink matches buyers with properties based on:

* Property Type
* Preferred Location
* Price Range

---

## Tech Stack

* **Frontend:** HTML, CSS, Bootstrap
* **Backend:** Python Flask
* **Database:** MySQL

---

## Project Structure

```bash
LandLink/
│
├── static/             # CSS, JS, Images
├── templates/          # HTML Templates
├── app.py              # Main Flask Application
├── database.sql        # Database Schema / Sample Data
└── README.md
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/landlink.git
cd landlink
```

### 2. Install Dependencies

```bash
pip install flask flask-mysqldb
```

### 3. Configure MySQL Database

* Create a MySQL database named `landlink`
* Import the provided SQL file:

```bash
mysql -u root -p landlink < database.sql
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```bash
http://127.0.0.1:5000/
```

---

## Future Improvements

* AI-Based Recommendation Enhancements
* Advanced Search Filters
* Property Image Upload Support
* Email / Notification System
* Admin Dashboard

---

## Contributors

* Ayesha Rahman
* Minahil Tahir
* Zaynab Naqqi

---

## License

This project is developed for educational/academic purposes.
