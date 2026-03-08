# Robotik Atölyesi Envanter Yönetim Sistemi

Bu sistem, robotik atölyesi için yerel ağda çalışan bir envanter yönetim ve talep takip uygulamasıdır.

## Kurulum Adımları

1. Python 3.8+ yüklü olduğundan emin olun.

2. Gerekli paketleri yükleyin:
   ```
   pip install -r requirements.txt
   ```

3. Excel dosyasını hazırlayın: `inventory.xlsx` adında bir dosya oluşturun. Sütunlar: name, description, quantity, category.

4. Veritabanını başlatın ve Excel'den veriyi aktarın:
   ```
   python import_excel.py
   ```

5. Uygulamayı çalıştırın:
   ```
   python app.py
   ```

6. Tarayıcıda http://localhost:5000 adresine gidin.

## Kullanım

- Ana sayfada ürünleri arayın ve sepete ekleyin.
- Sepetten talep formunu doldurun.
- Admin paneli için /admin'e gidin, şifre: admin123.

## Özellikler

- Ürün arama ve sepet sistemi.
- Talep formu.
- Admin paneli ile talep onay/red.
- SQLite veritabanı.
- Excel import.