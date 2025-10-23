import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash, check_password_hash
from io import BytesIO

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
login_manager = LoginManager(app)
mail = Mail(app)

from models import User, Book, Purchase


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def index():
    books = Book.query.all()
    return render_template('index.html', books=books)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        user = User(email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash('Registered. Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Logged in', 'success')
            return redirect(url_for('index'))
        flash('Invalid credentials', 'danger')
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out', 'info')
    return redirect(url_for('index'))


@app.route('/book/<int:book_id>')
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return render_template('book_detail.html', book=book)


@app.route('/purchase/<int:book_id>', methods=['POST'])
@login_required
def purchase(book_id):
    book = Book.query.get_or_404(book_id)
    # create purchase record
    purchase = Purchase(user_id=current_user.id, book_id=book.id, price=book.price)
    db.session.add(purchase)
    db.session.commit()

    # send email with attachment (PDF link simulated)
    msg = Message(subject=f'Your eBook: {book.title}', recipients=[current_user.email])
    msg.body = f'Thank you for your purchase. Attached is your ebook: {book.title}'

    # If book.file_path exists, attach file
    if book.file_path and os.path.exists(book.file_path):
        with open(book.file_path, 'rb') as f:
            data = f.read()
        msg.attach(filename=os.path.basename(book.file_path), content_type='application/pdf', data=data)
    else:
        # include a download link fallback
        msg.body += f"\n\nDownload link (simulated): {request.url_root.rstrip('/')}{url_for('download', purchase_id=purchase.id)}"

    # Only send email when mail server is configured; otherwise skip and rely on download link
    if app.config.get('MAIL_CONFIGURED'):
        mail.send(msg)
    else:
        # For local/dev runs, print to console (developer can check the download link)
        app.logger.info('Mail not configured; skipping send. Purchase download: %s', url_for('download', purchase_id=purchase.id, _external=True))

    flash('Purchase complete. PDF emailed to you.', 'success')
    return redirect(url_for('book_detail', book_id=book.id))


@app.route('/download/<int:purchase_id>')
@login_required
def download(purchase_id):
    p = Purchase.query.get_or_404(purchase_id)
    if p.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('index'))
    book = p.book
    if book.file_path and os.path.exists(book.file_path):
        return send_file(book.file_path, as_attachment=True)
    flash('File not available', 'warning')
    return redirect(url_for('book_detail', book_id=book.id))


@app.route('/account')
@login_required
def account():
    # show purchases with JOIN
    purchases = db.session.query(Purchase, Book).join(Book, Purchase.book_id == Book.id).filter(Purchase.user_id == current_user.id).all()
    # purchases is list of tuples (Purchase, Book)
    return render_template('account.html', purchases=purchases)


if __name__ == '__main__':
    app.run(debug=True)
