# Paket kurma
pip install paket_adi

# Belirli bir sürümü kurma
pip install paket_adi==2.32.3

# Mevcut paketi güncelleme
pip install --upgrade paket_adi

# Kurulu paketleri listeleme
pip list

# Paket kaldırma
pip uninstall paket_adi

# 1. Proje klasöründe sanal ortam oluştur
python -m venv .venv

# 2. Sanal ortamı aktifleştir
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (CMD):
.venv\Scripts\activate.bat
# Linux / macOS:
source .venv/bin/activate

# 3. Aktif ortamda paket kur
pip install requests