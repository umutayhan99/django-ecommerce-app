# Django E-Commerce Web Application

Python, Django ve Bootstrap 5 kullanılarak geliştirilmiş; ürün kataloğu, oturum tabanlı alışveriş sepeti, müşteri üyelik sistemi ve sipariş takibi sunan tam teşekküllü e-ticaret uygulaması.

## Özellikler
- **Ürün Kataloğu & Filtreleme:** Kategori bazlı dinamik ürün listeleme ve ürün detay sayfaları.
- **Session Tabanlı Alışveriş Sepeti:** Giriş yapmadan ürün ekleme, adet artırma/azaltma (`+`/`-`) ve ürün silme.
- **Müşteri Kimlik Doğrulama:** `make_password` / `check_password` ile şifrelenmiş kayıt (`Signup`), giriş (`Login`) ve çıkış (`Logout`) sistemi.
- **Sipariş Yönetimi (`Checkout` & `Orders`):** Teslimat bilgileriyle sipariş oluşturma, sepet sıfırlama ve geçmiş sipariş durumlarını görüntüleme.
- **Admin Paneli:** Kategori, ürün, müşteri ve siparişlerin tam yönetimi.

## Kullanılan Teknolojiler
- **Backend:** Python 3.12, Django 6.0
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Veritabanı:** SQLite

## Kurulum ve Çalıştırma
```bash
git clone [https://github.com/umutayhan99/django-ecommerce-app.git](https://github.com/umutayhan99/django-ecommerce-app.git)
cd django-ecommerce-app
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
