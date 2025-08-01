- **Backend:** FastAPI (Python)
- **Frontend:** HTML + JavaScript
- **Veritabanı:** MSSQL (SQL Server)
- **Bağlantı:** SQL bağlantısı `database.py` üzerinden yapılır

---

## 1. Proje Yapısı
proje-klasoru/
│
├── main.py # FastAPI uygulaması (backend)
├── database.py # Veritabanı bağlantı fonksiyonu
├── templates/
│ └── index.html # Ürün listeleme arayüzü
├── README.md # Proje açıklamaları (bu dosya)

### 2. Gerekli Kütüphaneler

Python ortamını hazırlayın ve şu komutu çalıştırarak FastAPI'yi ve Uvicorn'u yükleyin:

```bash
pip install fastapi uvicorn pyodbc

FastAPI Sunucusunu Başlat

uvicorn main:app --reload

### 3.Web Arayüzünü Kullanma
Tarayıcıda index.html dosyasını açın (örneğin templates/index.html)

Ürünler otomatik olarak listelenecektir.

Her ürünün yanında:

Satılacak ve Satılmayacak butonları vardır.

Bu butonlara tıkladığınızda ürünün satış durumu backend'e gönderilir ve güncellenir.

Not: Frontend ve backend aynı bilgisayarda çalıştığı için CORS ayarlarında allow_origins=["*"] kullanılmıştır. 
