# Robotik Atolyesi Envanter Yonetim Sistemi

Bu proje, robotik atolyesi icin hazirlanmis yerel ag odakli bir envanter ve talep takip uygulamasidir. Ogrenciler parcalari arayabilir, sepete ekleyebilir ve talep olusturabilir. Admin paneli ise talepleri onaylamak veya reddetmek icin kullanilir.

## Ozellikler

- Urun arama ve kategoriye gore envanter takibi
- Sepet uzerinden parca talebi olusturma
- Admin panelinde talep onaylama veya reddetme
- SQLite veritabani
- Excel dosyasindan urun import etme
- Ortam degiskenleriyle admin sifresi ve Flask secret key ayarlama

## Kurulum

Python 3.8 veya daha yeni bir surum kullanin.

Bagimliliklari yukleyin:

```powershell
pip install -r requirements.txt
```

Ornek ortam dosyasini kopyalayin:

```powershell
copy .env.example .env
```

`.env` dosyasindaki degerleri degistirin:

```text
ATOLYE_SECRET_KEY=uzun-rastgele-bir-secret-key
ATOLYE_ADMIN_PASSWORD=guclu-bir-admin-sifresi
ATOLYE_DEBUG=false
```

Guvenli secret key uretmek icin:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Excel dosyasindan veri aktarmak isterseniz `inventory.xlsx` dosyasini su sutunlarla hazirlayin:

```text
name, description, quantity, category
```

Ardindan import scriptini calistirin:

```powershell
python import_excel.py
```

Uygulamayi baslatin:

```powershell
python app.py
```

Tarayicida acin:

```text
http://localhost:5000
```

## Admin Girisi

Admin paneli:

```text
http://localhost:5000/admin
```

Admin sifresi repoda tutulmaz. Ilk calistirmadan once `ATOLYE_ADMIN_PASSWORD` degerini `.env` dosyasinda veya sistem ortam degiskenlerinde ayarlayin.

## Guvenlik Notlari

- Varsayilan admin sifresi yoktur.
- Flask `SECRET_KEY` repoda tutulmaz.
- `.env` dosyasi gercek sifreler icin kullanilmali ve Git'e eklenmemelidir.
- `debug=True` sadece yerel gelistirme icin kullanilmalidir. Canli veya okul aginda `ATOLYE_DEBUG=false` kullanin.

## Proje Durumu

Bu repo, robotik atolyesi icin temel envanter ve talep akisini gosteren Flask tabanli bir prototiptir. Sonraki iyi adimlar kullanici rolleri, parola hashleme, testler ve ekran goruntuleri eklemektir.
