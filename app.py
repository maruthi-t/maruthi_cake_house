"""
╔══════════════════════════════════════════════════════════════╗
║           MARUTHI CAKE HOUSE - Professional Backend          ║
║   Flask + MySQL + Real OTP + AI Assistant + Order History    ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
import random
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = "maruthi_cake_house_secret_2024"

# ──────────────────────────────────────────────
#  MYSQL CONFIGURATION  (Change as needed)
# ──────────────────────────────────────────────
app.config['MYSQL_HOST']     = 'localhost'
app.config['MYSQL_USER']     = 'root'
app.config['MYSQL_PASSWORD'] = 'Maruthi@123'   # ← Change your MySQL password
app.config['MYSQL_DB']       = 'maruthicakehouse'

mysql = MySQL(app)

# ──────────────────────────────────────────────
#  EMAIL CONFIGURATION  (Change to your Gmail)
# ──────────────────────────────────────────────
EMAIL_ADDRESS = "maruthipojar154@gmail.com"         # ← Your Gmail
EMAIL_PASSWORD = "fkksiwqvhekgsnqc"                 # ← Your Gmail App Password

# ──────────────────────────────────────────────
#  CAKES DATABASE
# ──────────────────────────────────────────────
cakes = [
    # BIRTHDAY CAKES (id 1–20)
    {"id":1,  "name":"Black Forest Cake",        "price":525,  "category":"birthday", "image":"images/birthday/cake1.jpg",  "rating":4.8, "reviews":210, "weight":"500g", "description":"A rich chocolate sponge layered with whipped cream, cherries and chocolate shavings."},
    {"id":2,  "name":"Chocolate Truffle Cake",   "price":475,  "category":"birthday", "image":"images/birthday/cake2.jpg",  "rating":4.7, "reviews":180, "weight":"500g", "description":"Decadent dark chocolate truffle with ganache coating."},
    {"id":3,  "name":"Vanilla Cream Cake",       "price":450,  "category":"birthday", "image":"images/birthday/cake3.jpg",  "rating":4.6, "reviews":160, "weight":"500g", "description":"Light and airy vanilla sponge with fresh cream frosting."},
    {"id":4,  "name":"Butterscotch Delight",     "price":500,  "category":"birthday", "image":"images/birthday/cake4.jpg",  "rating":4.9, "reviews":300, "weight":"500g", "description":"Creamy butterscotch cake with caramel drizzle and crunch."},
    {"id":5,  "name":"Strawberry Love Cake",     "price":520,  "category":"birthday", "image":"images/birthday/cake5.jpg",  "rating":4.5, "reviews":140, "weight":"500g", "description":"Fresh strawberry cake with cream and real fruit toppings."},
    {"id":6,  "name":"Red Velvet Cake",          "price":650,  "category":"birthday", "image":"images/birthday/cake6.jpg",  "rating":4.9, "reviews":410, "weight":"500g", "description":"Classic red velvet with cream cheese frosting and velvety texture."},
    {"id":7,  "name":"Pineapple Cake",           "price":430,  "category":"birthday", "image":"images/birthday/cake7.jpg",  "rating":4.4, "reviews":120, "weight":"500g", "description":"Tropical pineapple cream cake with fresh pineapple chunks."},
    {"id":8,  "name":"KitKat Chocolate Cake",    "price":700,  "category":"birthday", "image":"images/birthday/cake8.jpg",  "rating":4.8, "reviews":330, "weight":"500g", "description":"Chocolate cake surrounded by KitKat bars with chocolate drizzle."},
    {"id":9,  "name":"Oreo Cream Cake",          "price":550,  "category":"birthday", "image":"images/birthday/cake9.jpg",  "rating":4.7, "reviews":290, "weight":"500g", "description":"Oreo cookie cream cake with crushed Oreo crumbles on top."},
    {"id":10, "name":"Mango Magic Cake",         "price":600,  "category":"birthday", "image":"images/birthday/cake10.jpg", "rating":4.6, "reviews":200, "weight":"500g", "description":"Fresh mango pulp cake with alphonso mango cream layers."},
    {"id":11, "name":"Ferrero Rocher Cake",      "price":900,  "category":"birthday", "image":"images/birthday/cake11.jpg", "rating":5.0, "reviews":510, "weight":"500g", "description":"Premium hazelnut chocolate cake topped with Ferrero Rocher."},
    {"id":12, "name":"Blueberry Cake",           "price":580,  "category":"birthday", "image":"images/birthday/cake12.jpg", "rating":4.7, "reviews":240, "weight":"500g", "description":"Fresh blueberry cream cake with blueberry compote."},
    {"id":13, "name":"Chocolate Chip Cake",      "price":520,  "category":"birthday", "image":"images/birthday/cake13.jpg", "rating":4.5, "reviews":150, "weight":"500g", "description":"Soft cake with chocolate chips throughout and chocolate frosting."},
    {"id":14, "name":"Rainbow Birthday Cake",    "price":720,  "category":"birthday", "image":"images/birthday/cake14.jpg", "rating":4.8, "reviews":280, "weight":"500g", "description":"Colorful rainbow layered sponge with vanilla cream frosting."},
    {"id":15, "name":"Caramel Crunch Cake",      "price":640,  "category":"birthday", "image":"images/birthday/cake15.jpg", "rating":4.6, "reviews":190, "weight":"500g", "description":"Caramel sponge with crunchy toffee pieces and caramel sauce."},
    {"id":16, "name":"Coffee Mocha Cake",        "price":610,  "category":"birthday", "image":"images/birthday/cake16.jpg", "rating":4.7, "reviews":230, "weight":"500g", "description":"Rich coffee and mocha cream layered cake for coffee lovers."},
    {"id":17, "name":"White Forest Cake",        "price":530,  "category":"birthday", "image":"images/birthday/cake17.jpg", "rating":4.6, "reviews":175, "weight":"500g", "description":"White chocolate sponge with white cream and cherries."},
    {"id":18, "name":"Fruit Fantasy Cake",       "price":560,  "category":"birthday", "image":"images/birthday/cake18.jpg", "rating":4.5, "reviews":140, "weight":"500g", "description":"Fresh seasonal fruit cake with light cream and fruit glaze."},
    {"id":19, "name":"Dark Chocolate Cake",      "price":670,  "category":"birthday", "image":"images/birthday/cake19.jpg", "rating":4.9, "reviews":360, "weight":"500g", "description":"Intense dark chocolate ganache cake with cocoa dusting."},
    {"id":20, "name":"Choco Almond Cake",        "price":690,  "category":"birthday", "image":"images/birthday/cake20.jpg", "rating":4.8, "reviews":300, "weight":"500g", "description":"Chocolate almond cake with roasted almonds and chocolate mousse."},

    # WEDDING CAKES (id 21–40)
    {"id":21, "name":"Royal Wedding Cake",       "price":2500, "category":"wedding",  "image":"images/wedding/cake21.jpg",  "rating":5.0, "reviews":150, "weight":"2kg",  "description":"Majestic 3-tier royal wedding cake with fondant decorations."},
    {"id":22, "name":"Elegant White Wedding",    "price":2400, "category":"wedding",  "image":"images/wedding/cake22.jpg",  "rating":4.9, "reviews":140, "weight":"2kg",  "description":"Pure white elegance with lace patterns and pearl details."},
    {"id":23, "name":"Floral Wedding Cake",      "price":2600, "category":"wedding",  "image":"images/wedding/cake23.jpg",  "rating":4.8, "reviews":130, "weight":"2kg",  "description":"Beautiful fresh floral wedding cake with roses and peonies."},
    {"id":24, "name":"Golden Theme Cake",        "price":2800, "category":"wedding",  "image":"images/wedding/cake24.jpg",  "rating":4.9, "reviews":180, "weight":"2kg",  "description":"Opulent gold-themed wedding cake with gold leaf decorations."},
    {"id":25, "name":"Classic Tier Cake",        "price":3000, "category":"wedding",  "image":"images/wedding/cake25.jpg",  "rating":5.0, "reviews":210, "weight":"3kg",  "description":"Traditional 4-tier classic wedding cake for grand celebrations."},
    {"id":26, "name":"Luxury Wedding Cake",      "price":3200, "category":"wedding",  "image":"images/wedding/cake26.jpg",  "rating":4.9, "reviews":195, "weight":"3kg",  "description":"Luxury fondant wedding cake with crystal-like sugar decorations."},
    {"id":27, "name":"Rose Wedding Cake",        "price":2700, "category":"wedding",  "image":"images/wedding/cake27.jpg",  "rating":4.8, "reviews":150, "weight":"2kg",  "description":"Romantic rose-covered wedding cake with cream roses and ribbons."},
    {"id":28, "name":"Pastel Wedding Cake",      "price":2550, "category":"wedding",  "image":"images/wedding/cake28.jpg",  "rating":4.7, "reviews":120, "weight":"2kg",  "description":"Soft pastel ombre wedding cake with watercolor effect."},
    {"id":29, "name":"Pearl Design Cake",        "price":2900, "category":"wedding",  "image":"images/wedding/cake29.jpg",  "rating":4.9, "reviews":165, "weight":"2kg",  "description":"Elegant pearl-adorned wedding cake with satin ribbon details."},
    {"id":30, "name":"Diamond Wedding Cake",     "price":3500, "category":"wedding",  "image":"images/wedding/cake30.jpg",  "rating":5.0, "reviews":230, "weight":"3kg",  "description":"Diamond-pattern wedding cake with edible silver and pearls."},
    {"id":31, "name":"Minimal Wedding Cake",     "price":2300, "category":"wedding",  "image":"images/wedding/cake31.jpg",  "rating":4.7, "reviews":115, "weight":"2kg",  "description":"Clean minimal design wedding cake with simple elegance."},
    {"id":32, "name":"Creamy Floral Cake",       "price":2600, "category":"wedding",  "image":"images/wedding/cake32.jpg",  "rating":4.8, "reviews":140, "weight":"2kg",  "description":"Buttercream floral wedding cake with hand-piped flower details."},
    {"id":33, "name":"White Rose Cake",          "price":2750, "category":"wedding",  "image":"images/wedding/cake33.jpg",  "rating":4.9, "reviews":155, "weight":"2kg",  "description":"All-white rose cascade wedding cake for pure romance."},
    {"id":34, "name":"Elegant Gold Cake",        "price":3100, "category":"wedding",  "image":"images/wedding/cake34.jpg",  "rating":5.0, "reviews":210, "weight":"3kg",  "description":"Gold accented elegant wedding cake with geometric patterns."},
    {"id":35, "name":"Modern Wedding Cake",      "price":2950, "category":"wedding",  "image":"images/wedding/cake35.jpg",  "rating":4.8, "reviews":150, "weight":"2kg",  "description":"Contemporary modern design wedding cake with clean lines."},
    {"id":36, "name":"Designer Wedding Cake",    "price":3300, "category":"wedding",  "image":"images/wedding/cake36.jpg",  "rating":4.9, "reviews":180, "weight":"3kg",  "description":"Custom designer wedding cake with hand-painted florals."},
    {"id":37, "name":"Royal Cream Cake",         "price":3400, "category":"wedding",  "image":"images/wedding/cake37.jpg",  "rating":5.0, "reviews":205, "weight":"3kg",  "description":"Royally decorated cream wedding cake with golden crowns."},
    {"id":38, "name":"Luxury Floral Cake",       "price":3600, "category":"wedding",  "image":"images/wedding/cake38.jpg",  "rating":4.9, "reviews":170, "weight":"3kg",  "description":"Luxury sugar-craft floral wedding cake with artisan details."},
    {"id":39, "name":"Elegant Pink Cake",        "price":2500, "category":"wedding",  "image":"images/wedding/cake39.jpg",  "rating":4.8, "reviews":150, "weight":"2kg",  "description":"Blush pink dreamy wedding cake with pink roses."},
    {"id":40, "name":"Grand Wedding Cake",       "price":4000, "category":"wedding",  "image":"images/wedding/cake40.jpg",  "rating":5.0, "reviews":300, "weight":"4kg",  "description":"Grand 5-tier extravagant wedding cake for royal celebrations."},

    # ANNIVERSARY / NEW YEAR CAKES (id 41–60)
    {"id":41, "name":"Heart Anniversary Cake",   "price":700,  "category":"newyear",  "image":"images/newyear/cake41.jpg",  "rating":4.8, "reviews":200, "weight":"500g", "description":"Heart-shaped anniversary cake with love message and roses."},
    {"id":42, "name":"Love Couple Cake",         "price":750,  "category":"newyear",  "image":"images/newyear/cake42.jpg",  "rating":4.7, "reviews":180, "weight":"500g", "description":"Couple-themed cake with fondant figurines and love decorations."},
    {"id":43, "name":"Golden Anniversary Cake",  "price":850,  "category":"newyear",  "image":"images/newyear/cake43.jpg",  "rating":4.9, "reviews":260, "weight":"500g", "description":"Golden 50th anniversary cake with elegant gold decorations."},
    {"id":44, "name":"Silver Anniversary Cake",  "price":800,  "category":"newyear",  "image":"images/newyear/cake44.jpg",  "rating":4.8, "reviews":210, "weight":"500g", "description":"Silver anniversary cake with pearl and silver accents."},
    {"id":45, "name":"Rose Love Cake",           "price":780,  "category":"newyear",  "image":"images/newyear/cake45.jpg",  "rating":4.6, "reviews":150, "weight":"500g", "description":"Romantic rose-topped love cake with red velvet interior."},
    {"id":46, "name":"Romantic Cake",            "price":820,  "category":"newyear",  "image":"images/newyear/cake46.jpg",  "rating":4.7, "reviews":170, "weight":"500g", "description":"Deeply romantic chocolate cake with heart decorations."},
    {"id":47, "name":"Couple Theme Cake",        "price":900,  "category":"newyear",  "image":"images/newyear/cake47.jpg",  "rating":4.9, "reviews":240, "weight":"500g", "description":"Custom couple theme cake with personalized message."},
    {"id":48, "name":"Elegant Love Cake",        "price":870,  "category":"newyear",  "image":"images/newyear/cake48.jpg",  "rating":4.8, "reviews":200, "weight":"500g", "description":"Elegant love-themed cake with buttercream flowers."},
    {"id":49, "name":"Chocolate Anniversary",    "price":760,  "category":"newyear",  "image":"images/newyear/cake49.jpg",  "rating":4.7, "reviews":160, "weight":"500g", "description":"Rich chocolate anniversary cake with ganache and truffles."},
    {"id":50, "name":"Red Velvet Love Cake",     "price":920,  "category":"newyear",  "image":"images/newyear/cake50.jpg",  "rating":4.9, "reviews":270, "weight":"500g", "description":"Red velvet love cake with cream cheese frosting and hearts."},
    {"id":51, "name":"Heart Chocolate Cake",     "price":800,  "category":"newyear",  "image":"images/newyear/cake51.jpg",  "rating":4.8, "reviews":190, "weight":"500g", "description":"Chocolate heart cake with praline filling."},
    {"id":52, "name":"Premium Love Cake",        "price":950,  "category":"newyear",  "image":"images/newyear/cake52.jpg",  "rating":5.0, "reviews":310, "weight":"500g", "description":"Premium love cake with Belgian chocolate and edible gold."},
    {"id":53, "name":"Floral Anniversary Cake",  "price":880,  "category":"newyear",  "image":"images/newyear/cake53.jpg",  "rating":4.8, "reviews":205, "weight":"500g", "description":"Floral anniversary cake with sugar craft flowers."},
    {"id":54, "name":"White Love Cake",          "price":790,  "category":"newyear",  "image":"images/newyear/cake54.jpg",  "rating":4.7, "reviews":150, "weight":"500g", "description":"Pure white love cake with delicate sugar pearl details."},
    {"id":55, "name":"Golden Heart Cake",        "price":930,  "category":"newyear",  "image":"images/newyear/cake55.jpg",  "rating":4.9, "reviews":250, "weight":"500g", "description":"Golden heart anniversary cake with salted caramel."},
    {"id":56, "name":"Couple Celebration Cake",  "price":860,  "category":"newyear",  "image":"images/newyear/cake56.jpg",  "rating":4.8, "reviews":210, "weight":"500g", "description":"Couple celebration cake with custom photo print."},
    {"id":57, "name":"Luxury Anniversary Cake",  "price":980,  "category":"newyear",  "image":"images/newyear/cake57.jpg",  "rating":5.0, "reviews":290, "weight":"500g", "description":"Luxury anniversary cake with Ferrero Rocher and roses."},
    {"id":58, "name":"Romantic Floral Cake",     "price":910,  "category":"newyear",  "image":"images/newyear/cake58.jpg",  "rating":4.9, "reviews":260, "weight":"500g", "description":"Romantic hand-crafted floral cake with cream roses."},
    {"id":59, "name":"Elegant Heart Cake",       "price":870,  "category":"newyear",  "image":"images/newyear/cake59.jpg",  "rating":4.7, "reviews":180, "weight":"500g", "description":"Elegant heart-shaped cake with pink and red decorations."},
    {"id":60, "name":"Forever Love Cake",        "price":1000, "category":"newyear",  "image":"images/newyear/cake60.jpg",  "rating":5.0, "reviews":350, "weight":"500g", "description":"The ultimate love cake for forever moments with Belgian chocolate."},
]


# ──────────────────────────────────────────────
#  EMAIL SENDER
# ──────────────────────────────────────────────
def send_otp_email(to_email, otp, name="User"):
    try:
        msg = MIMEMultipart("alternative")
        msg['Subject'] = "🎂 Maruthi Cake House — Your OTP Verification Code"
        msg['From']    = EMAIL_ADDRESS
        msg['To']      = to_email

        html = f"""
        <div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;
                    border:1px solid #eee;border-radius:12px;overflow:hidden;">
          <div style="background:linear-gradient(135deg,#d4145a,#fbb03b);padding:30px;text-align:center;">
            <h1 style="color:white;margin:0;font-size:28px;">🎂 Maruthi Cake House</h1>
            <p style="color:rgba(255,255,255,0.9);margin:8px 0 0;">Your Sweet Moments, Delivered Fresh</p>
          </div>
          <div style="padding:30px;background:#fff;">
            <h2 style="color:#333;">Hi {name},</h2>
            <p style="color:#555;">Your verification code is:</p>
            <div style="background:#f8f8f8;border-radius:10px;padding:20px;text-align:center;margin:20px 0;">
              <span style="font-size:40px;font-weight:bold;letter-spacing:12px;color:#d4145a;">{otp}</span>
            </div>
            <p style="color:#888;font-size:13px;">This OTP expires in <b>10 minutes</b>. Do not share it with anyone.</p>
          </div>
          <div style="background:#f0f0f0;padding:15px;text-align:center;">
            <p style="color:#aaa;font-size:12px;margin:0;">📍 Jayanagar 7th Block, Bengaluru | 📞 9353217991</p>
          </div>
        </div>
        """

        msg.attach(MIMEText(html, "html"))
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


def send_order_email(to_email, order_details):
    """Send order confirmation email."""
    try:
        msg = MIMEMultipart("alternative")
        msg['Subject'] = "✅ Order Confirmed — Maruthi Cake House"
        msg['From']    = EMAIL_ADDRESS
        msg['To']      = to_email

        items_html = "".join([
            f"<tr><td style='padding:8px;border-bottom:1px solid #eee;'>{i['name']}</td>"
            f"<td style='padding:8px;border-bottom:1px solid #eee;text-align:center;'>{i['qty']}</td>"
            f"<td style='padding:8px;border-bottom:1px solid #eee;text-align:right;'>₹{i['price']*i['qty']}</td></tr>"
            for i in order_details.get('items', [])
        ])

        html = f"""
        <div style="font-family:Arial,sans-serif;max-width:500px;margin:auto;">
          <div style="background:linear-gradient(135deg,#d4145a,#fbb03b);padding:25px;text-align:center;border-radius:12px 12px 0 0;">
            <h1 style="color:white;margin:0;">🎂 Maruthi Cake House</h1>
          </div>
          <div style="padding:25px;border:1px solid #eee;border-top:none;">
            <h2 style="color:#27ae60;">✅ Order Confirmed!</h2>
            <p>Order ID: <b>#{order_details.get('order_id','')}</b></p>
            <table style="width:100%;border-collapse:collapse;">
              <tr style="background:#f5f5f5;">
                <th style="padding:10px;text-align:left;">Item</th>
                <th style="padding:10px;text-align:center;">Qty</th>
                <th style="padding:10px;text-align:right;">Amount</th>
              </tr>
              {items_html}
            </table>
            <p style="text-align:right;font-size:18px;font-weight:bold;margin-top:15px;">
              Total: ₹{order_details.get('total',0)}
            </p>
            <p>Payment: {order_details.get('payment','')}</p>
            <p style="color:#888;font-size:13px;">Estimated delivery: 45–60 minutes 🚀</p>
          </div>
        </div>
        """
        msg.attach(MIMEText(html, "html"))
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_email, msg.as_string())
    except Exception as e:
        print(f"Order email error: {e}")


# ══════════════════════════════════════════════
#  ROUTES
# ══════════════════════════════════════════════

# ── HOME PAGE ─────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html",
                           user=session.get("user"),
                           cart_count=len(session.get("cart", [])))


# ── REGISTER PAGE ─────────────────────────────
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    message_type = ""

    if request.method == "POST":
        action = request.form.get("action")

        if action == "send_otp":
            name      = request.form.get("name", "").strip()
            email     = request.form.get("email", "").strip()
            password  = request.form.get("password", "").strip()
            confirm   = request.form.get("confirm_password", "").strip()

            if not all([name, email, password, confirm]):
                message = "Please fill all fields."
                message_type = "error"
            elif password != confirm:
                message = "Passwords do not match!"
                message_type = "error"
            elif len(password) < 6:
                message = "Password must be at least 6 characters."
                message_type = "error"
            else:
                # Check if email already exists
                cur = mysql.connection.cursor()
                cur.execute("SELECT id FROM users WHERE email=%s", [email])
                existing = cur.fetchone()
                cur.close()

                if existing:
                    message = "Email already registered. Please login."
                    message_type = "error"
                else:
                    otp = str(random.randint(100000, 999999))
                    session["reg_otp"]      = otp
                    session["reg_email"]    = email
                    session["reg_name"]     = name
                    session["reg_password"] = generate_password_hash(password)

                    success = send_otp_email(email, otp, name)
                    if success:
                        message = f"OTP sent to {email} ✅ Please check your inbox."
                        message_type = "success"
                    else:
                        message = "Failed to send OTP. Check email config."
                        message_type = "error"

        elif action == "verify_otp":
            entered_otp = request.form.get("otp", "").strip()

            if entered_otp == session.get("reg_otp"):
                # Create user in DB
                cur = mysql.connection.cursor()
                cur.execute("""
                    INSERT INTO users (name, email, password, created_at)
                    VALUES (%s, %s, %s, NOW())
                """, [session["reg_name"], session["reg_email"], session["reg_password"]])
                mysql.connection.commit()
                cur.close()

                # Log registration
                cur = mysql.connection.cursor()
                cur.execute("""
                    INSERT INTO login_history (email, action, timestamp)
                    VALUES (%s, 'registered', NOW())
                """, [session["reg_email"]])
                mysql.connection.commit()
                cur.close()

                session.pop("reg_otp", None)
                session.pop("reg_password", None)
                message = "Registration successful! Please login."
                message_type = "success"
            else:
                message = "Invalid OTP. Please try again."
                message_type = "error"

    return render_template("register.html",
                           message=message,
                           message_type=message_type,
                           otp_sent=bool(session.get("reg_otp")),
                           reg_email=session.get("reg_email", ""))


# ── LOGIN PAGE (Email + Password only — no OTP) ──────────
@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    message_type = ""

    if request.method == "POST":
        email    = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        cur = mysql.connection.cursor()
        cur.execute("SELECT id, name, email, password FROM users WHERE email=%s", [email])
        user = cur.fetchone()
        cur.close()

        if user and check_password_hash(user[3], password):
            session["user"] = {
                "id":    user[0],
                "name":  user[1],
                "email": user[2]
            }
            cur = mysql.connection.cursor()
            cur.execute("""
                INSERT INTO login_history (email, action, timestamp)
                VALUES (%s, 'login', NOW())
            """, [email])
            mysql.connection.commit()
            cur.close()
            return redirect(url_for("home_page"))
        else:
            message = "Invalid email or password. Please try again."
            message_type = "error"

    return render_template("login.html",
                           message=message,
                           message_type=message_type)


# ── HOME PAGE (after login) ───────────────────
@app.route("/home")
def home_page():
    if not session.get("user"):
        return redirect(url_for("login"))
    return render_template("home.html",
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── CAKES PAGE ────────────────────────────────
@app.route("/cakes")
def cakes_page():
    if not session.get("user"):
        return redirect(url_for("login"))

    category = request.args.get("category", "all")
    search   = request.args.get("search", "").lower()

    filtered = cakes
    if category != "all":
        filtered = [c for c in filtered if c["category"] == category]
    if search:
        filtered = [c for c in filtered if search in c["name"].lower()]

    return render_template("cakes.html",
                           cakes=filtered,
                           user=session["user"],
                           category=category,
                           search=search,
                           cart_count=len(session.get("cart", [])))


# ── CAKE DETAIL ───────────────────────────────
@app.route("/cake/<int:id>")
def cake_detail(id):
    if not session.get("user"):
        return redirect(url_for("login"))

    cake = next((c for c in cakes if c["id"] == id), None)
    if not cake:
        return "Cake not found", 404

    related = [c for c in cakes if c["category"] == cake["category"] and c["id"] != id][:4]
    return render_template("cake_detail.html",
                           cake=cake,
                           related=related,
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── DIRECT ORDER ──────────────────────────────
@app.route("/order/<int:id>")
def direct_order(id):
    if not session.get("user"):
        return redirect(url_for("login"))

    cake = next((c for c in cakes if c["id"] == id), None)
    if not cake:
        return "Cake not found", 404

    session["direct_order"] = {
        "id":    id,
        "name":  cake["name"],
        "price": cake["price"],
        "image": cake["image"],
        "qty":   1
    }
    return redirect(url_for("order_page"))


@app.route("/order_page", methods=["GET", "POST"])
def order_page():
    if not session.get("user"):
        return redirect(url_for("login"))

    order = session.get("direct_order")
    if not order:
        return redirect(url_for("cakes_page"))

    if request.method == "POST":
        qty = int(request.form.get("qty", 1))
        order["qty"] = qty
        session["direct_order"] = order
        return redirect(url_for("address"))

    return render_template("order.html",
                           order=order,
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── CART ROUTES ───────────────────────────────
@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):
    if not session.get("user"):
        return redirect(url_for("login"))

    cake = next((c for c in cakes if c["id"] == id), None)
    if not cake:
        return "Cake not found", 404

    cart = session.get("cart", [])
    for item in cart:
        if item["id"] == id:
            item["qty"] += 1
            session["cart"] = cart
            return redirect(url_for("cart_page"))

    cart.append({
        "id":    cake["id"],
        "name":  cake["name"],
        "price": cake["price"],
        "image": cake["image"],
        "qty":   1
    })
    session["cart"] = cart
    return redirect(url_for("cart_page"))


@app.route("/cart")
def cart_page():
    if not session.get("user"):
        return redirect(url_for("login"))

    cart  = session.get("cart", [])
    total = sum(i["price"] * i["qty"] for i in cart)
    return render_template("cart.html",
                           cart=cart,
                           total=total,
                           user=session["user"],
                           cart_count=len(cart))


@app.route("/increase/<int:id>")
def increase(id):
    cart = session.get("cart", [])
    for item in cart:
        if item["id"] == id:
            item["qty"] += 1
    session["cart"] = cart
    return redirect(url_for("cart_page"))


@app.route("/decrease/<int:id>")
def decrease(id):
    cart = session.get("cart", [])
    for item in cart:
        if item["id"] == id and item["qty"] > 1:
            item["qty"] -= 1
    cart = [i for i in cart if i["qty"] > 0]
    session["cart"] = cart
    return redirect(url_for("cart_page"))


@app.route("/remove/<int:id>")
def remove_item(id):
    cart = [i for i in session.get("cart", []) if i["id"] != id]
    session["cart"] = cart
    return redirect(url_for("cart_page"))


# ── ADDRESS ───────────────────────────────────
@app.route("/address", methods=["GET", "POST"])
def address():
    if not session.get("user"):
        return redirect(url_for("login"))

    if request.method == "POST":
        session["address"] = {
            "name":     request.form.get("full_name"),
            "phone":    request.form.get("phone"),
            "house":    request.form.get("house"),
            "city":     request.form.get("city"),
            "district": request.form.get("district"),
            "state":    request.form.get("state"),
            "pincode":  request.form.get("pincode"),
        }
        return redirect(url_for("payment"))

    return render_template("address.html",
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── PAYMENT ───────────────────────────────────
@app.route("/payment")
def payment():
    if not session.get("user"):
        return redirect(url_for("login"))

    order = session.get("direct_order")
    cart  = session.get("cart", [])
    items = [order] if order else cart
    total = sum(i["price"] * i["qty"] for i in items)

    return render_template("payment.html",
                           items=items,
                           total=total,
                           address=session.get("address", {}),
                           user=session["user"],
                           cart_count=len(cart))


# ── PLACE ORDER ───────────────────────────────
@app.route("/place_order", methods=["POST"])
def place_order():
    if not session.get("user"):
        return redirect(url_for("login"))

    method   = request.form.get("method")
    user     = session["user"]
    order    = session.get("direct_order")
    cart     = session.get("cart", [])
    address  = session.get("address", {})
    items    = [order] if order else cart
    total    = sum(i["price"] * i["qty"] for i in items)

    cur = mysql.connection.cursor()

    # Insert into order_history
    for item in items:
        cur.execute("""
            INSERT INTO order_history
            (user_email, cake_name, price, quantity, payment_method,
             address_city, address_house, ordered_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, NOW())
        """, (user["email"],
              item["name"],
              item["price"],
              item["qty"],
              method,
              address.get("city", ""),
              address.get("house", "")))

    order_id = cur.lastrowid
    mysql.connection.commit()
    cur.close()

    # Send confirmation email
    send_order_email(user["email"], {
        "order_id": order_id,
        "items":    items,
        "total":    total,
        "payment":  method
    })

    session["last_order"] = {
        "id":      order_id,
        "items":   items,
        "total":   total,
        "payment": method,
        "address": address
    }

    session.pop("cart", None)
    session.pop("direct_order", None)
    return redirect(url_for("order_success"))


# ── ORDER SUCCESS ─────────────────────────────
@app.route("/order_success")
def order_success():
    if not session.get("user"):
        return redirect(url_for("login"))

    last_order = session.get("last_order", {})
    return render_template("order_success.html",
                           order=last_order,
                           user=session["user"])


# ── ORDER HISTORY ─────────────────────────────
@app.route("/orders")
def order_history():
    if not session.get("user"):
        return redirect(url_for("login"))

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT id, cake_name, price, quantity, payment_method,
               address_city, ordered_at
        FROM order_history
        WHERE user_email = %s
        ORDER BY ordered_at DESC
    """, [session["user"]["email"]])
    rows = cur.fetchall()
    cur.close()

    orders = []
    for r in rows:
        orders.append({
            "id":       r[0],
            "name":     r[1],
            "price":    r[2],
            "qty":      r[3],
            "payment":  r[4],
            "city":     r[5],
            "date":     r[6].strftime("%d %b %Y, %I:%M %p") if r[6] else ""
        })

    return render_template("orders.html",
                           orders=orders,
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── LOGIN HISTORY ─────────────────────────────
@app.route("/login_history")
def login_history():
    if not session.get("user"):
        return redirect(url_for("login"))

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT action, timestamp FROM login_history
        WHERE email = %s ORDER BY timestamp DESC LIMIT 20
    """, [session["user"]["email"]])
    rows = cur.fetchall()
    cur.close()

    history = [{"action": r[0],
                "time": r[1].strftime("%d %b %Y, %I:%M %p") if r[1] else ""}
               for r in rows]

    return render_template("login_history.html",
                           history=history,
                           user=session["user"],
                           cart_count=len(session.get("cart", [])))


# ── AI ASSISTANT ──────────────────────────────
@app.route("/ai_chat", methods=["POST"])
def ai_chat():
    msg = request.json.get("message", "").lower().strip()
    user = session.get("user", {})
    name = user.get("name", "there")

    responses = {
        # Greetings
        ("hello", "hi", "hey", "namaste"): f"Hello {name}! 👋 Welcome to Maruthi Cake House! How can I sweeten your day? 🎂",
        ("good morning",): "Good morning! 🌸 Start your day with a delicious cake from Maruthi Cake House!",
        ("good evening",): "Good evening! 🌙 Perfect time to order a cake. What can I help you with?",

        # Cakes & Products
        ("birthday cake",): "🎂 We have 20 amazing Birthday Cakes! From ₹430 (Pineapple) to ₹900 (Ferrero Rocher). Best seller: Red Velvet Cake ₹650!",
        ("wedding cake",): "💍 Our Wedding Cakes start from ₹2300. Most loved: Grand Wedding Cake (₹4000, 5-tier). Perfect for royal celebrations!",
        ("anniversary",): "💕 We have 20 Anniversary & New Year cakes from ₹700. Try our Forever Love Cake ₹1000 — rated 5 stars! ⭐",
        ("best cake", "popular cake", "top cake"): "🏆 Our top sellers: 1. Ferrero Rocher Cake ₹900  2. Red Velvet ₹650  3. KitKat Cake ₹700. All rated 4.8+ stars!",
        ("chocolate cake",): "🍫 Chocolate lovers rejoice! We have Black Forest (₹525), Chocolate Truffle (₹475), Dark Chocolate (₹670), KitKat (₹700) and many more!",
        ("price", "cost", "rate", "how much"): "💰 Cakes start from ₹430! Birthday cakes: ₹430–₹900. Wedding cakes: ₹2300–₹4000. Anniversary: ₹700–₹1000.",
        ("cheap", "affordable", "budget"): "💸 Our most affordable cakes: Pineapple Cake ₹430, Vanilla Cream ₹450, Chocolate Truffle ₹475. All delicious!",
        ("expensive", "premium", "luxury"): "👑 Our premium selection: Grand Wedding Cake ₹4000, Luxury Floral ₹3600, Royal Cream ₹3400. True masterpieces!",
        ("discount", "offer", "coupon", "sale"): "🎉 Use code MARUTHI10 for 10% off your first order! Also get free delivery on orders above ₹1000!",
        ("custom", "customise", "personalized"): "✏️ Yes! We do custom cakes with personal messages, photo prints, and special designs. Contact us at 9353217991.",
        ("veg", "eggless"): "🌱 All our cakes can be made eggless on request! Just mention it in the order notes or call us.",

        # Ordering
        ("order", "how to order", "buy"): "🛒 Easy! Browse cakes → Click 'Order Now' or 'Add to Cart' → Enter address → Choose payment → Done! Delivery in 45-60 mins! 🚀",
        ("cart",): "🛒 Your cart is available at the top right. You can add multiple cakes, increase/decrease quantity, and checkout!",
        ("cancel order",): "❌ To cancel, please call us immediately at 9353217991. Orders can be cancelled within 30 minutes of placing.",
        ("track order",): "📍 You can view your order status in 'My Orders' section. For real-time updates, call 9353217991.",
        ("modify order",): "📝 Need to change your order? Call us at 9353217991 within 30 minutes. We'll do our best to accommodate!",

        # Delivery
        ("delivery", "deliver"): "🚚 We deliver within 45–60 minutes! Free delivery on orders above ₹1000. Delivery charges: ₹40 for orders below ₹1000.",
        ("delivery area", "location", "where"): "📍 We deliver across Bengaluru! Our shop is at Jayanagar 7th Block, Bengaluru. Call 9353217991 for exact coverage.",
        ("delivery time", "how long", "when"): "⏰ Fresh cakes delivered in 45–60 minutes! For large wedding cakes, please order 24 hours in advance.",
        ("same day", "urgent", "fast"): "⚡ Yes! Same-day delivery available for most cakes. For urgent orders, call 9353217991 directly.",

        # Payment
        ("payment", "pay", "how to pay"): "💳 We accept: Cash on Delivery, GPay, PhonePe, Paytm, UPI. All payments are secure!",
        ("gpay", "phonepe", "paytm", "upi"): "📱 Yes! We accept GPay, PhonePe, Paytm and all UPI apps. Scan QR code on payment page.",
        ("cash", "cod"): "💵 Yes! Cash on Delivery is available. Pay when your cake arrives fresh at your door!",
        ("card",): "💳 Currently we support UPI apps (GPay, PhonePe, Paytm) and Cash on Delivery. Online card coming soon!",

        # Contact & Support
        ("contact", "phone", "number", "call"): "📞 Call us: 9353217991\n📧 Email: maruthicakehouse@gmail.com\n📍 Jayanagar 7th Block, Bengaluru",
        ("address", "shop address"): "📍 Maruthi Cake House\nJayanagar 7th Block,\nBengaluru, Karnataka — 560041",
        ("timing", "open", "hours", "working hours"): "🕐 We're open from 8:00 AM to 10:00 PM every day including Sundays! 🎂",
        ("closed", "holiday"): "We operate 365 days a year! No holidays — because sweet moments can happen any day! 🎉",

        # Account
        ("register", "sign up", "create account"): "📝 Click 'Register' on the login page. Enter name, email, password → verify OTP → done! Quick and easy!",
        ("forgot password", "reset password"): "🔑 Go to login page → click 'Forgot Password' → enter email → OTP sent → reset password. Easy!",
        ("otp", "otp not received"): "📧 OTP is sent to your registered email. Check spam/junk folder too! OTP expires in 10 minutes. Need help? Call us!",
        ("logout",): "👋 Click the 'Logout' button in the top navigation. See you soon! 🎂",
        ("my orders", "order history"): "📦 Click 'My Orders' in the navigation to see all your past orders with dates and details!",

        # Quality & Ingredients
        ("fresh", "quality", "ingredients"): "✨ We use 100% fresh ingredients! No preservatives. Baked daily with premium quality chocolate, cream and fruits.",
        ("how many days", "expire", "shelf life"): "📅 Cakes are best consumed within 2 days. Keep refrigerated. Wedding cakes can last 3–4 days properly stored.",
        ("allergy", "allergen", "gluten"): "⚠️ Please call 9353217991 to discuss allergies. We can customize for nut-free, gluten-free needs in advance.",
        ("taste", "flavor", "flavour"): "😋 Our most popular flavors: Chocolate, Vanilla, Red Velvet, Butterscotch, and Black Forest. All made fresh daily!",

        # Feedback
        ("feedback", "complaint", "review", "rating"): "⭐ We love hearing from you! Email maruthicakehouse@gmail.com or call 9353217991. Your feedback makes us better!",
        ("thank", "thanks", "awesome", "great"): f"😊 Thank you, {name}! It's our pleasure to serve you. Enjoy your cake! 🎂",
        ("bye", "goodbye", "take care"): f"👋 Goodbye, {name}! Visit us again soon. Have a sweet day! 🎂",
    }

    for keywords, reply in responses.items():
        if any(kw in msg for kw in keywords):
            return jsonify({"reply": reply})

    return jsonify({"reply": f"Hi {name}! 😊 I didn't quite understand that. I can help with:\n• 🎂 Cake types & prices\n• 🚚 Delivery info\n• 💳 Payment methods\n• 📦 Order tracking\n• 📞 Contact us\n\nJust ask anything! Or call us at 9353217991."})


# ── LOGOUT ────────────────────────────────────
@app.route("/logout")
def logout():
    if session.get("user"):
        try:
            cur = mysql.connection.cursor()
            cur.execute("""
                INSERT INTO login_history (email, action, timestamp)
                VALUES (%s, 'logout', NOW())
            """, [session["user"]["email"]])
            mysql.connection.commit()
            cur.close()
        except:
            pass
    session.clear()
    return redirect(url_for("login"))


# ──────────────────────────────────────────────

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
