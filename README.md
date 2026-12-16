# 🎂 Maruthi Cake House — Cake Shop Management System

A full-stack online cake shop built with **Python (Flask)** and **MySQL**. Customers can register with email OTP, browse 60 cakes, order, pay and download invoices. The shop owner gets an admin dashboard to see users, orders and revenue.

---

## 📸 Screenshots

| Home | Cakes | Cart |
|------|-------|------|
| ![Home](screenshots/home.png) | ![Cakes](screenshots/cakes.png) | ![Cart](screenshots/cart.png) |

| Order History | Invoice | Admin Dashboard |
|---------------|---------|-----------------|
| ![Orders](screenshots/orders.png) | ![Invoice](screenshots/invoice.png) | ![Admin](screenshots/admin.png) |

---

## ✨ Features

### Customer
- 📝 **Registration with Email OTP** (Gmail SMTP, OTP expires in 10 minutes)
- 🔐 **Secure login** with hashed passwords and strong-password validation
- 🎂 **60 cakes** in 3 categories: Birthday, Wedding, New Year / Anniversary
- 🔍 **Search and category filter**
- 🛒 **Cart** with add, increase, decrease and remove
- ⚡ **Direct "Order Now"** for a single cake
- 📍 **Address and payment flow** (Cash on Delivery, UPI)
- 📧 **Order confirmation email**
- 🧾 **Invoice** with 5% GST and delivery charge
- 📦 **Order history** and 🕐 **login history**
- 🤖 **AI assistant chatbot** for cakes, prices, delivery, payment and support

### Admin
- 🔑 Admin login
- 👥 View all registered users
- 📊 Total orders and total revenue
- 🔎 View any user's orders and login history

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, Flask |
| Database | MySQL (flask-mysqldb) |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Email | SMTP (Gmail) |
| Security | Werkzeug password hashing, python-dotenv |

---

## 📁 Project Structure

```
maruthi_cake_house/
├── app.py                # Flask application (routes, logic)
├── database_setup.sql    # MySQL tables
├── requirements.txt      # Python dependencies
├── .env.example          # Template for environment variables
├── .gitignore            # Files hidden from GitHub
├── README.md
├── templates/            # HTML pages
├── static/               # CSS, JS, cake images
└── screenshots/          # README screenshots
```

---

## ⚙️ Setup and Run

### 1. Clone the project
```bash
git clone https://github.com/maruthi-t/cake-shop-management.git
cd cake-shop-management
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\Activate.ps1        # Windows
source venv/bin/activate          # Mac / Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
> `flask-mysqldb` needs `mysqlclient`. If it fails to install on Windows, install a matching `mysqlclient` wheel for your Python version.

### 4. Create the database
Open MySQL Workbench, then run `database_setup.sql`, or:
```bash
mysql -u root -p < database_setup.sql
```

### 5. Configure environment variables
Copy `.env.example` to `.env` and fill in your values:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=maruthicakehouse

SECRET_KEY=your_secret_key

GMAIL_USER=your_gmail@gmail.com
GMAIL_APP_PASSWORD=your_16_char_app_password

ADMIN_EMAIL=your_admin_email@gmail.com
ADMIN_PASSWORD=your_admin_password
```
> Create a Gmail App Password at https://myaccount.google.com/apppasswords (2-Step Verification must be on).
> The `.env` file must be in the **same folder as `app.py`**.

### 6. Run
```bash
python app.py
```
Open **http://localhost:5000**

Admin panel: **http://localhost:5000/admin/login**

---

## 🗄️ Database Tables

| Table | Purpose |
|-------|---------|
| `users` | Registered customers (name, email, hashed password) |
| `login_history` | Register, login and logout activity |
| `order_history` | Orders with cake, price, quantity, payment, city and status |

---

## 🔐 Security Notes

- Passwords are stored as hashes, never as plain text
- Secrets are loaded from `.env`, which is excluded by `.gitignore`
- Never upload your real `.env` to GitHub

---

## 🚀 Future Improvements

- Online payment gateway integration
- Forgot-password flow
- Move the cake catalog from code into the database with an admin editor
- Real-time order status tracking

---

## 👨‍💻 Developer

**Maruthi T** — Python Full Stack Developer (MCA, Bengaluru University)

- 🔗 [LinkedIn](https://www.linkedin.com/in/maruthi-t-663784427)
- 🐙 [GitHub](https://github.com/maruthi-t)
- 📧 maruthipojar154@gmail.com

---

⭐ If you like this project, please give it a star!
