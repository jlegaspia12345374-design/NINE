from flask import Flask, render_template, request, redirect, url_for, session
from Database import get_connection
import os

app = Flask(__name__)
app.secret_key = 'secretnilord'


@app.route('/')
def main():
    return render_template('Main.html')


@app.route('/about')
def about():
    return render_template('About.html')


@app.route('/explore')
def explore():
    return render_template('explore.html')


@app.route('/order')
def order():
    if 'user_id' not in session:  
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT ID, username, usermail, userpass FROM users WHERE ID = %s", (user_id,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template('order.html', user=user)

@app.route('/truedashboard')
def truedashboard():
    return render_template('truedashboard.html')

@app.route('/pending')
def pending():
    return render_template('pending.html')

@app.route('/cashpayment')
def cashpayment():
    return render_template('cashpayment.html')

@app.route('/onlinepayment')
def onlinepayment():
    return render_template('onlinepayment.html')


@app.route('/admin', methods=['GET', 'POST'])
def admin():

    if request.method == 'POST':
        adminname = request.form['adminname']
        adminpass = request.form['adminpass']

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM admin WHERE adminname = %s AND adminpass = %s",
                       (adminname, adminpass))
        admin = cursor.fetchone()

        cursor.close()
        conn.close()

        if admin:
            session['admin_logged_in'] = True
            session['adminname'] = admin['adminname']
            return redirect(url_for('truedashboard'))
        else:
            error = "Invalid admin username or password."
            return render_template('admin.html', error=error)
        
    return render_template('admin.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/editdashboard')
def editdashboard():
    return render_template('editdashboard.html')

@app.route('/displaydashboard')
def displaydashboard():
    return render_template('displaydashboard.html')

@app.route('/deletedashboard')
def deletedashboard():
    return render_template('deletedashboard.html')

@app.route('/deleteusers')
def deleteusers():
    return render_template('deleteusers.html')

@app.route('/deleteaccessories')
def deleteaccessories():
    return render_template('deleteaccessories.html')

@app.route('/deletemetals')
def deletemetals():
    return render_template('deletemetals.html')

@app.route('/deletejewels')
def deletejewels():
    return render_template('deletejewels.html')

@app.route('/deletedesigns')
def deletedesigns():
    return render_template('deletedesigns.html')

@app.route('/editusers')
def editusers():
    return render_template('editusers.html')

@app.route('/editaccessories')
def editaccessories():
    return render_template('editaccessories.html')

@app.route('/editmetals')
def editmetals():
    return render_template('editmetals.html')

@app.route('/editjewels')
def editjewels():
    return render_template('editjewels.html')

@app.route('/editdesigns')
def editdesigns():
    return render_template('editdesigns.html')

@app.route('/displayusers')
def displayusers():
    """
    READ - list all users
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT ID, username, userpass, usermail FROM users ORDER BY ID ASC")
    all_users = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('displayusers.html', users=all_users)

@app.route('/displayaccessories')
def displayaccessories():
    """
    READ — list all accessories
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT accessessories, price
        FROM accessories
        ORDER BY accessessories ASC
    """
    cursor.execute(query)
    all_accessories = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('displayaccessories.html', accessories=all_accessories)

@app.route('/displaymetals')
def displaymetals():
    """
    READ — list all metals
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT metals, price
        FROM metals
        ORDER BY metals ASC
    """
    cursor.execute(query)
    all_metals = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('displaymetals.html', metals=all_metals)


@app.route('/displayjewels')
def displayjewels():
    """
    READ — list all jewels
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT Jewels, Price
        FROM jewels
        ORDER BY Jewels ASC
    """
    cursor.execute(query)
    all_jewels = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('displayjewels.html', jewels=all_jewels)

@app.route('/displaydesigns')
def displaydesigns():
    """
    READ — list all jewels
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT Design, Price
        FROM designs
        ORDER BY Design ASC
    """
    cursor.execute(query)
    all_designs = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('displaydesigns.html', designs=all_designs)

@app.route('/home')
def home():
    return render_template('Home.html')

@app.route('/metals')
def metals():
    return render_template('metals.html')

@app.route('/designs')
def designs():
    return render_template('designs.html')

@app.route('/jewels')
def jewels():
    return render_template('jewels.html')

@app.route('/addusers', methods=['GET', 'POST'])
def addusers():
    """
    CREATE - add a new user
    """
    if request.method == 'POST':
        username = request.form['username']
        usermail = request.form['usermail']
        userpass = request.form['userpass']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT ID FROM users WHERE username = %s OR usermail = %s", (username, usermail))
        exists = cursor.fetchone()

        if exists:
            cursor.close()
            conn.close()
            return "Username or email already exists!", 400

        cursor.execute(
            "INSERT INTO users (username, userpass, usermail) VALUES (%s, %s, %s)",
            (username, userpass, usermail)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return redirect(url_for('users'))

    return render_template('addusers.html')

@app.route('/addjewels', methods=['GET', 'POST'])
def addjewels():
    """
    CREATE - Add a new jewel
    """
    if request.method == 'POST':
        jewel_name = request.form['jewel_name']
        jewel_price = request.form['jewel_price']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT Jewels FROM jewels WHERE Jewels = %s", (jewel_name,))
        exists = cursor.fetchone()

        if exists:
            cursor.close()
            conn.close()
            return "This jewel already exists!", 400

        cursor.execute(
            "INSERT INTO jewels (Jewels, Price) VALUES (%s, %s)",
            (jewel_name, jewel_price)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for('jewels'))   

    return render_template('addjewels.html')

@app.route('/addmetals', methods=['GET', 'POST'])
def addmetals():
    """
    CREATE - add new metal
    """
    if request.method == 'POST':
        metal = request.form['metals']
        price = request.form['price']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT metals FROM metals WHERE metals = %s", (metal,))
        exists = cursor.fetchone()

        if exists:
            cursor.close()
            conn.close()
            return "Metal already exists!", 400

        cursor.execute(
            "INSERT INTO metals (metals, price) VALUES (%s, %s)",
            (metal, price)
        )
        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for('metals'))

    return render_template('addmetals.html')

@app.route('/adddesigns', methods=['GET', 'POST'])
def adddesigns():
    """
    CREATE - add a new design
    """
    if request.method == 'POST':
        design = request.form['design']
        price = request.form['price']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT Design FROM designs WHERE Design = %s", (design,))
        exists = cursor.fetchone()

        if exists:
            cursor.close()
            conn.close()
            return "Design already exists!", 400

        cursor.execute(
            "INSERT INTO designs (Design, Price) VALUES (%s, %s)",
            (design, price)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return redirect(url_for('designs'))
    
    return render_template('adddesigns.html')
    
@app.route('/addaccessories', methods=['GET', 'POST'])
def addaccessories():
    """
    CREATE - add a new accessory
    """
    if request.method == 'POST':
        accessory = request.form['accessory']
        price = request.form['price']

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT accessories FROM accessories WHERE accessories = %s", (accessory,))
        exists = cursor.fetchone()

        if exists:
            cursor.close()
            conn.close()
            return "Accessory already exists!", 400

        cursor.execute(
            "INSERT INTO accessories (accessories, price) VALUES (%s, %s)",
            (accessory, price)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return redirect(url_for('accessories'))

    return render_template('addaccessories.html')


@app.route('/accessories')
def accessories():
    return render_template('accessories.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s AND userpass = %s", (username, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            session['user_id'] = user['ID']         
            session['username'] = user['username']  
            return redirect(url_for('profile'))
        else:
            error = "Invalid username or password."
            return render_template('login.html', error=error)

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return "Passwords do not match!"

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE username = %s OR usermail = %s", (username, email))
        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            conn.close()
            return "Username or email already exists!"

        cursor.execute("""
            INSERT INTO users (username, usermail, userpass)
            VALUES (%s, %s, %s)
        """, (username, email, password))

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/profile')
def profile():
    if 'user_id' not in session:  
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT ID, username, usermail, userpass FROM users WHERE ID = %s", (user_id,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template('profile.html', user=user)

@app.route('/editprofile', methods=['GET', 'POST'])
def editprofile():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']

        cursor.execute("""
            UPDATE users 
             username = %s, email = %s, 
            WHERE id = %s
        """, (username, email, user_id))

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for('profile'))
    else:
        cursor.execute("SELECT ID, username, usermail, userpass FROM users WHERE ID = %s", (user_id,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        return render_template('editprofile.html', user=user)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.getenv("PORT",5000)))