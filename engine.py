import re
from datetime import datetime


class ServiceBot:

    def __init__(self):

        # ===== FSM STATE =====
        self.state = "MENU"
        self.data = {}

        self.queue = 1
        self.bookings = []

        self.price = {
            "motor": {"ganti oli": 75000, "tune up": 120000},
            "mobil": {"ganti oli": 150000, "tune up": 300000}
        }

    # ================= MENU =================
    def menu(self):
        return """
🚘 SERVICE BOT FSM

1. Booking Service
2. Estimasi Biaya
3. Help
4. Exit

Ketik angka:
"""

    # ================= VALIDATION =================
    def validate_phone(self, text):
        return text.isdigit()

    def validate_vehicle(self, text):
        return text in ["motor", "mobil"]

    def validate_plate(self, text):
        pattern = r"^[A-Z]{1,2}\s?\d{1,4}\s?[A-Z]{0,3}$"
        return re.match(pattern, text.upper())

    def normalize_service(self, text):
        text = text.lower()
        if "oli" in text:
            return "ganti oli"
        if "tune" in text:
            return "tune up"
        return None

    # ================= HELP =================
    def help(self):
        return """
📌 HELP MENU

- Pilih 1 untuk booking
- Pilih 2 untuk estimasi
- Isi data sesuai instruksi
- Format plat: B 1234 ABC
"""

    # ================= MAIN FSM =================
    def step(self, msg):

        msg = msg.strip().lower()

        # ===== MENU =====
        if self.state == "MENU":

            if msg == "1":
                self.state = "NAME"
                return "📌 Nama Anda?"

            if msg == "2":
                self.state = "EST_VEHICLE"
                return "🚗 Motor / Mobil?"

            if msg == "3":
                return self.help()

            if msg == "4":
                self.state = "EXIT"
                return "👋 Sistem dimatikan"

            return self.menu()

        # ===== BOOKING FLOW =====
        if self.state == "NAME":
            self.data["name"] = msg
            self.state = "PHONE"
            return "📱 Nomor HP?"

        if self.state == "PHONE":
            if not self.validate_phone(msg):
                return "❌ HP harus angka"
            self.data["phone"] = msg
            self.state = "PLATE"
            return "🔢 Plat nomor kendaraan?"

        if self.state == "PLATE":
            if not self.validate_plate(msg):
                return "❌ Format plat salah (contoh: B 1234 ABC)"
            self.data["plate"] = msg.upper()
            self.state = "VEHICLE"
            return "🚗 Motor / Mobil?"

        if self.state == "VEHICLE":
            if not self.validate_vehicle(msg):
                return "❌ hanya motor atau mobil"
            self.data["vehicle"] = msg
            self.state = "SERVICE"
            return "🛠 Ganti Oli / Tune Up?"

        if self.state == "SERVICE":

            service = self.normalize_service(msg)
            if not service:
                return "❌ service tidak valid"

            self.data["service"] = service
            self.state = "DATE"
            return "📅 Tanggal booking? (YYYY-MM-DD)"

        if self.state == "DATE":
            try:
                datetime.strptime(msg, "%Y-%m-%d")
                self.data["date"] = msg
                self.state = "TIME"
                return "⏰ Jam booking? (HH:MM)"
            except:
                return "❌ format tanggal salah"

        if self.state == "TIME":
            try:
                datetime.strptime(msg, "%H:%M")
                self.data["time"] = msg
                self.state = "REVIEW"

                return f"""
📋 REVIEW

Nama: {self.data['name']}
HP: {self.data['phone']}
Plat: {self.data['plate']}
Kendaraan: {self.data['vehicle']}
Service: {self.data['service']}
Tanggal: {self.data['date']}
Jam: {self.data['time']}

✔ Ketik YA / TIDAK
"""
            except:
                return "❌ format jam salah"

        if self.state == "REVIEW":

            if msg == "ya":

                self.data["ticket"] = self.queue
                self.bookings.append(self.data.copy())
                self.queue += 1

                self.state = "MENU"
                self.data = {}

                return f"""
🎟 BOOKING BERHASIL #{self.queue-1}

{self.menu()}
"""

            self.state = "MENU"
            self.data = {}
            return "❌ dibatalkan\n" + self.menu()

        # ===== ESTIMASI =====
        if self.state == "EST_VEHICLE":
            if not self.validate_vehicle(msg):
                return "❌ hanya motor/mobil"
            self.temp_vehicle = msg
            self.state = "EST_SERVICE"
            return "🛠 Service?"

        if self.state == "EST_SERVICE":

            service = self.normalize_service(msg)
            if not service:
                return "❌ invalid service"

            price = self.price[self.temp_vehicle][service]
            self.state = "MENU"

            return f"""
💰 ESTIMASI

{self.temp_vehicle} - {service}
Rp {price:,}

{self.menu()}
"""

        return self.menu()
