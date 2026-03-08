from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, Product, Request, RequestItem
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
db.init_app(app)

# Admin şifresi (basit için)
ADMIN_PASSWORD = 'admin123'

@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    products = Product.query.filter(Product.name.contains(query)).all()
    return render_template('index.html', products=products, query=query)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    product_id = int(request.form['product_id'])
    quantity = int(request.form['quantity'])
    if 'cart' not in session:
        session['cart'] = {}
    session['cart'][str(product_id)] = quantity
    session.modified = True
    flash('Ürün sepete eklendi.')
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    cart_items = []
    if 'cart' in session:
        for pid, qty in session['cart'].items():
            product = db.session.get(Product, int(pid))
            if product:
                cart_items.append({'product': product, 'quantity': qty})
    return render_template('cart.html', cart_items=cart_items)

@app.route('/request_form', methods=['GET', 'POST'])
def request_form():
    if request.method == 'POST':
        student_name = request.form['student_name']
        student_id = request.form['student_id']
        project_purpose = request.form['project_purpose']
        usage_reason = request.form['usage_reason']
        
        req = Request(student_name=student_name, student_id=student_id,
                      project_purpose=project_purpose, usage_reason=usage_reason)
        db.session.add(req)
        db.session.flush()  # ID almak için
        
        for pid, qty in session.get('cart', {}).items():
            item = RequestItem(request_id=req.id, product_id=int(pid), quantity=qty)
            db.session.add(item)
        
        db.session.commit()
        session.pop('cart', None)
        flash('Talebiniz gönderildi.')
        return redirect(url_for('index'))
    
    return render_template('request_form.html')

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        password = request.form['password']
        if password == ADMIN_PASSWORD:
            session['admin'] = True
            return redirect(url_for('admin_panel'))
        else:
            flash('Yanlış şifre.')
    return render_template('admin.html')

@app.route('/admin_panel')
def admin_panel():
    if not session.get('admin'):
        return redirect(url_for('admin'))
    requests = Request.query.all()
    return render_template('admin_panel.html', requests=requests)

@app.route('/approve/<int:req_id>')
def approve(req_id):
    if not session.get('admin'):
        return redirect(url_for('admin'))
    req = db.session.get(Request, req_id)
    if req and req.status == 'Beklemede':
        req.status = 'Onaylandı'
        for item in req.items:
            product = item.product
            if product.quantity >= item.quantity:
                product.quantity -= item.quantity
            else:
                flash('Yetersiz stok.')
                return redirect(url_for('admin_panel'))
        db.session.commit()
        flash('Talep onaylandı.')
    return redirect(url_for('admin_panel'))

@app.route('/reject/<int:req_id>')
def reject(req_id):
    if not session.get('admin'):
        return redirect(url_for('admin'))
    req = db.session.get(Request, req_id)
    if req and req.status == 'Beklemede':
        req.status = 'Reddedildi'
        db.session.commit()
        flash('Talep reddedildi.')
    return redirect(url_for('admin_panel'))

@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Örnek veri ekle
        if not Product.query.first():
            products = [
                Product(name='Arduino Uno', description='Mikrodenetleyici kartı', quantity=10, category='Elektronik'),
                Product(name='Raspberry Pi', description='Tek kartlı bilgisayar', quantity=5, category='Bilgisayar'),
                Product(name='Servo Motor', description='Döner motor', quantity=20, category='Motor'),
                Product(name='LED', description='Işık yayan diyot', quantity=100, category='Işık'),
                Product(name='Breadboard', description='Devre tahtası', quantity=15, category='Araç')
            ]
            db.session.add_all(products)
            db.session.commit()
    app.run(host='0.0.0.0', port=5000, debug=True)