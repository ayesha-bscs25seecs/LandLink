from flask import Flask, render_template, request, session, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.secret_key = 'landlink_secret_key'

ALLOWED_PROPERTY_TYPES = {
    "residential",
    "plot/land",
    "commercial office"
}

# MySQL Config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Ayesharahman@313'
app.config['MYSQL_DB'] = 'landlink'

mysql = MySQL(app)

# MATCHING ENGINE
def regenerate_all_matches():
    cur = mysql.connection.cursor()

    cur.execute("DELETE FROM matches")

    cur.execute("""
        INSERT INTO matches (buyer_id, property_id)
        SELECT br.buyer_id, p.property_id
        FROM buyer_requirements br
        JOIN properties p
            ON LOWER(br.property_type) = LOWER(p.property_type)
        WHERE p.price BETWEEN br.min_price AND br.max_price
        AND LOWER(p.location) LIKE CONCAT('%', LOWER(br.location), '%')
    """)

    mysql.connection.commit()
    cur.close()


# HOME
@app.route('/')
def index():
    return render_template('index.html')


# SIGNUP PAGE
@app.route('/signup')
def signup_page():
    return render_template('signup.html')


# LOGIN PAGE
@app.route('/login')
def login_page():
    return render_template('login.html')


# BUYER DASHBOARD
@app.route('/buyer-dashboard')
def buyer_dashboard():
    cursor = mysql.connection.cursor()
    buyer_id = session.get('user_id')

    if not buyer_id:
        return redirect('/login')

    query = """
    SELECT COUNT(*)
    FROM buyer_requirements br
    JOIN properties p 
        ON LOWER(br.property_type) = LOWER(p.property_type)
    WHERE 
        br.buyer_id = %s
        AND p.price BETWEEN br.min_price AND br.max_price
        AND LOWER(p.location) LIKE CONCAT('%%', LOWER(br.location), '%%')
    """

    cursor.execute(query, (buyer_id,))
    total_matches = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM buyer_requirements WHERE buyer_id = %s",
        (buyer_id,)
    )
    total_requirements = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM messages WHERE receiver_id = %s",
        (buyer_id,)
    )
    total_messages = cursor.fetchone()[0]

    cursor.close()

    return render_template(
        'buyer-dashboard.html',
        total_matches=total_matches,
        total_requirements=total_requirements,
        total_messages=total_messages
    )

# AGENT DASHBOARD
@app.route('/agent-dashboard')
def agent_dashboard():
    agent_id = session.get('user_id')

    if not agent_id:
        return redirect('/login')

    cur = mysql.connection.cursor()

    # 1. Total listings
    cur.execute("SELECT COUNT(*) FROM properties WHERE agent_id = %s", (agent_id,))
    total_listings = cur.fetchone()[0]

    # 2. Interested buyers (unique)
    cur.execute("""
        SELECT COUNT(DISTINCT m.buyer_id)
        FROM matches m
        JOIN properties p ON m.property_id = p.property_id
        WHERE p.agent_id = %s
    """, (agent_id,))
    interested_buyers = cur.fetchone()[0]

    # 3. Total matches count
    cur.execute("""
        SELECT COUNT(*)
        FROM matches m
        JOIN properties p ON m.property_id = p.property_id
        WHERE p.agent_id = %s
    """, (agent_id,))
    total_matches = cur.fetchone()[0]

    # 4. ACTUAL MATCHED PROPERTIES
    cur.execute("""
        SELECT 
            m.match_id,
            m.buyer_id,
            m.property_id,
            m.matched_at,
            p.property_type,
            p.location,
            p.price,
            p.status
        FROM matches m
        JOIN properties p ON m.property_id = p.property_id
        WHERE p.agent_id = %s
        ORDER BY m.matched_at DESC
    """, (agent_id,))

    matched_properties = cur.fetchall()

    cur.close()

    return render_template(
        'agent-dashboard.html',
        total_listings=total_listings,
        interested_buyers=interested_buyers,
        total_matches=total_matches,
        matched_properties=matched_properties
    )

# AGENT MATCHES PAGE
@app.route('/agent-matches')
def agent_matches():
    agent_id = session.get('user_id')

    if not agent_id:
        return redirect('/login')

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT 
            m.match_id,
            m.buyer_id,
            m.property_id,
            m.matched_at,
            p.property_type,
            p.location,
            p.price,
            p.status
        FROM matches m
        JOIN properties p ON m.property_id = p.property_id
        WHERE p.agent_id = %s
        ORDER BY m.matched_at DESC
    """, (agent_id,))

    matches = cur.fetchall()
    cur.close()

    return render_template('agent-matches.html', matches=matches)
# ADMIN DASHBOARD
@app.route('/admin-dashboard')
def admin_dashboard():
    if session.get('role') != 'admin':
        return redirect('/')

    view = request.args.get('view', 'dashboard')
    cur = mysql.connection.cursor()

    data = None
    stats = {}

    if view == 'dashboard':
        cur.execute("SELECT COUNT(*) FROM users")
        stats['users'] = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM users WHERE role = 'agent'")
        stats['agents'] = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM users WHERE role = 'buyer'")
        stats['buyers'] = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM properties")
        stats['properties'] = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM buyer_requirements")
        stats['requirements'] = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM matches")
        stats['matches'] = cur.fetchone()[0]

    elif view == 'users':
        cur.execute("SELECT * FROM users")
        data = cur.fetchall()

    elif view == 'agents':
        cur.execute("SELECT * FROM users WHERE role = 'agent'")
        data = cur.fetchall()

    elif view == 'listings':
        cur.execute("SELECT * FROM properties")
        data = cur.fetchall()

    elif view == 'matches':
        cur.execute("""
            SELECT m.match_id, m.buyer_id, m.property_id, m.matched_at, p.agent_id
            FROM matches m
            JOIN properties p ON m.property_id = p.property_id
        """)
        data = cur.fetchall()

    return render_template('admin-dashboard.html', view=view, data=data, stats=stats)


# DELETE USER
@app.route('/admin/delete_user/<int:user_id>')
def delete_user(user_id):
    if session.get('role') != 'admin':
        return redirect('/')

    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
    mysql.connection.commit()

    return redirect('/admin-dashboard?view=users')


# MAKE ADMIN
@app.route('/admin/make_admin/<int:user_id>')
def make_admin(user_id):
    if session.get('role') != 'admin':
        return redirect('/')

    cur = mysql.connection.cursor()
    cur.execute("UPDATE users SET role = 'admin' WHERE user_id = %s", (user_id,))
    mysql.connection.commit()

    return redirect('/admin-dashboard?view=users')

@app.route('/buyer-requirements-page')
def buyer_requirements_page():
    return render_template('buyer-requirements.html')

# BUYER REQUIREMENTS PAGE
@app.route('/buyer-my-requirements')
def buyer_my_requirements():
    if session.get('role') != 'buyer':
        return redirect('/')

    buyer_id = session.get('user_id')

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM buyer_requirements WHERE buyer_id = %s", (buyer_id,))
    requirements = cur.fetchall()

    return render_template('buyer-my-requirements.html', requirements=requirements)


# DELETE REQUIREMENT
@app.route('/buyer/delete-requirement/<int:req_id>')
def delete_requirement(req_id):
    if session.get('role') != 'buyer':
        return redirect('/')

    buyer_id = session.get('user_id')

    cur = mysql.connection.cursor()
    cur.execute("""
        DELETE FROM buyer_requirements 
        WHERE requirement_id = %s AND buyer_id = %s
    """, (req_id, buyer_id))

    mysql.connection.commit()
    regenerate_all_matches()

    return redirect('/buyer-my-requirements')


# EDIT REQUIREMENT (FIXED)
@app.route('/buyer/edit-requirement/<int:req_id>', methods=['GET', 'POST'])
def edit_requirement(req_id):

    if session.get('role') != 'buyer':
        return redirect('/')

    cur = mysql.connection.cursor()
    buyer_id = session.get('user_id')

    cur.execute("""
        SELECT * FROM buyer_requirements
        WHERE requirement_id = %s AND buyer_id = %s
    """, (req_id, buyer_id))

    requirement = cur.fetchone()

    if not requirement:
        return "Unauthorized", 403

    if request.method == 'POST':
        property_type = request.form['property_type']
        location = request.form['location']
        min_price = request.form['min_price']
        max_price = request.form['max_price']
        min_size = request.form['min_size']
        max_size = request.form['max_size']
        rooms = request.form['rooms']
        furnished = request.form['furnished']

        cur.execute("""
            UPDATE buyer_requirements
            SET property_type=%s,
                location=%s,
                min_price=%s,
                max_price=%s,
                min_size=%s,
                max_size=%s,
                rooms=%s,
                furnished=%s
            WHERE requirement_id=%s AND buyer_id=%s
        """, (
            property_type, location, min_price, max_price,
            min_size, max_size, rooms, furnished,
            req_id, buyer_id
        ))

        mysql.connection.commit()
        regenerate_all_matches()

        return redirect('/buyer-my-requirements')

    return render_template('edit-requirement.html', requirement=requirement)


# AGENT LISTINGS
@app.route('/agent-listings')
def agent_listings():
    cursor = mysql.connection.cursor()
    agent_id = session.get('user_id')

    if not agent_id:
        return redirect('/login')

    cursor.execute("""
        SELECT property_type, location, price
        FROM properties
        WHERE agent_id = %s
    """, (agent_id,))

    listings = cursor.fetchall()
    cursor.close()

    return render_template('agent-listings.html', listings=listings)


# BUYER MATCHES
@app.route('/buyer-matches')
def buyer_matches():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    buyer_id = session['user_id']

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT 
            p.property_type,
            p.location,
            p.price,
            p.agent_id
        FROM matches m
        JOIN properties p ON m.property_id = p.property_id
        WHERE m.buyer_id = %s
    """, (buyer_id,))

    matches = cursor.fetchall()

    return render_template('buyer-matches.html', matches=matches)

# SIGNUP
@app.route('/signup', methods=['POST'])
def signup():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    role = request.form['role']

    cursor = mysql.connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
            (name, email, password, role)
        )
        mysql.connection.commit()

        user_id = cursor.lastrowid
        session.clear()
        session['user_id'] = user_id
        session['role'] = role

        return redirect(f'/{role}-dashboard')

    except Exception:
        return "Email already exists", 400


# LOGIN
@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    role = request.form['role']

    cursor = mysql.connection.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s AND role=%s",
        (email, password, role)
    )

    user = cursor.fetchone()

    if user:
        session.clear()
        session['user_id'] = user[0]
        session['role'] = user[4]
        return redirect(f'/{role}-dashboard')

    return "Invalid credentials", 401


# ADD REQUIREMENT
@app.route('/add-requirement', methods=['POST'])
def add_requirement():
    buyer_id = session.get('user_id')

    property_type = request.form['property_type']

    if property_type not in ALLOWED_PROPERTY_TYPES:
        return "Invalid property type", 400

    location = request.form['location']
    min_price = request.form['min_price']
    max_price = request.form['max_price']
    min_size = request.form['min_size']
    max_size = request.form['max_size']
    rooms = request.form['rooms']
    furnished = request.form['furnished']

    furnished = 1 if furnished.lower() in ['yes', 'true', '1'] else 0

    cursor = mysql.connection.cursor()
    cursor.execute("""
        INSERT INTO buyer_requirements
        (buyer_id, property_type, location, min_price, max_price, min_size, max_size, rooms, furnished)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        buyer_id, property_type, location, min_price, max_price,
        min_size, max_size, rooms, furnished
    ))

    mysql.connection.commit()
    regenerate_all_matches()

    return redirect('/buyer-dashboard')


@app.route('/agent-add-property-page', methods=['GET', 'POST'])
def add_property():
    agent_id = session.get('user_id')

    if not agent_id:
        return redirect('/login')

    if request.method == 'POST':
        try:
            property_type = request.form['property_type']

            if property_type not in ALLOWED_PROPERTY_TYPES:
                return "Invalid property type", 400

            location = request.form['location']
            price = request.form['price']
            size = request.form['size']
            rooms = request.form.get('rooms')
            furnished = int(request.form.get('furnished', 0))
            status = request.form.get('status')
            description = request.form.get('description')

            cur = mysql.connection.cursor()
            cur.execute("""
                INSERT INTO properties
                (agent_id, property_type, location, price, size, rooms, furnished, status, description)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                agent_id, property_type, location, price,
                size, rooms, furnished, status, description
            ))

            mysql.connection.commit()
            cur.close()

            regenerate_all_matches()
            return redirect('/agent-dashboard')

        except Exception as e:
            return str(e), 500

    return render_template('agent-add-property.html')


@app.route('/messenger')
def messenger():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    role = session['role']

    # OPTIONAL: auto-open specific chat
    selected_user = request.args.get('user_id')

    cur = mysql.connection.cursor()

    if role == 'buyer':
        cur.execute("""
            SELECT DISTINCT u.user_id, u.name
            FROM matches m
            JOIN properties p ON m.property_id = p.property_id
            JOIN users u ON p.agent_id = u.user_id
            WHERE m.buyer_id = %s
        """, (user_id,))
    else:
        cur.execute("""
            SELECT DISTINCT u.user_id, u.name
            FROM matches m
            JOIN users u ON m.buyer_id = u.user_id
            JOIN properties p ON m.property_id = p.property_id
            WHERE p.agent_id = %s
        """, (user_id,))

    users = cur.fetchall()

    if selected_user:
        try:
            selected_user = int(float(selected_user))
        except:
            selected_user = None

    return render_template(
        'messenger.html',
        users=users,
        selected_user=selected_user
    )
@app.route('/get_messages/<int:user_id>')
def get_messages(user_id):
    if 'user_id' not in session:
        return {"messages": []}

    current_user = session['user_id']

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT sender_id, message, sent_at
        FROM messages
        WHERE (sender_id=%s AND receiver_id=%s)
           OR (sender_id=%s AND receiver_id=%s)
        ORDER BY sent_at
    """, (current_user, user_id, user_id, current_user))

    msgs = cur.fetchall()

    result = []
    for m in msgs:
        result.append({
            "from": "me" if m[0] == current_user else "them",
            "text": m[1]
        })

    return {"messages": result}

@app.route('/send_message', methods=['POST'])
def send_message():
    if 'user_id' not in session:
        return {"status": "error"}

    sender = session['user_id']
    receiver = request.form['receiver_id']
    text = request.form['message']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO messages (sender_id, receiver_id, message)
        VALUES (%s, %s, %s)
    """, (sender, receiver, text))

    mysql.connection.commit()

    return {"status": "ok"}

if __name__ == '__main__':
    app.run(debug=True)