# Muhammad Fachry Shalahuddin Rusamsi - 5027241031
# Prabaswara Febrian Winandika - 5027241069
# Gemilang Ananda Lingua - 5027241076

import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import uuid
import os

try:
    from PIL import Image, ImageTk, ImageOps
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

ctk.set_appearance_mode("dark")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# ==========================================
# 1. CORE MATHEMATICS RSA (FROM SCRATCH)
# ==========================================

# [RUMUS: GCD] - Algoritma Euclidean untuk mencari FPB: gcd(e, phi) == 1
def gcd(a, b):
    # Mencari FPB (Greatest Common Divisor) dengan Algoritma Euclidean
    # Digunakan untuk memastikan kunci publik e relatif prima dengan phi: gcd(e, phi) == 1
    while b != 0:
        a, b = b, a % b  # Ganti a dengan b, dan b dengan sisa bagi (a % b)
    return a             # Saat sisa bagi bernilai 0, maka a adalah FPB-nya

# [RUMUS: EXTENDED-GCD] - Algoritma Euclidean Diperluas: a*x + b*y = gcd(a, b)
def extended_gcd(a, b):
    # Algoritma Euclidean yang Diperluas (Extended Euclidean Algorithm)
    # Mencari koefisien Identitas Bezout: a*x + b*y = gcd(a, b) untuk menghitung kunci privat d
    if a == 0:
        return b, 0, 1   # Base case: jika a = 0, maka gcd = b, x = 0, y = 1
    gcd_val, x1, y1 = extended_gcd(b % a, a) # Rekursi dengan sisa bagi b % a
    x = y1 - (b // a) * x1                   # Hitung mundur koefisien x
    y = x1                                   # Hitung mundur koefisien y
    return gcd_val, x, y

# [RUMUS: MOD-INVERSE] - Invers Perkalian Modular: (d * e) ≡ 1 (mod phi)
def mod_inverse(e, phi):
    # Menghitung Invers Perkalian Modular: (d * e) ≡ 1 (mod phi)
    # Digunakan KPU untuk menghasilkan Kunci Privat (d) pembuka kotak suara
    gcd_val, x, y = extended_gcd(e, phi)
    if gcd_val != 1:
        raise Exception("Modular inverse tidak ada") # Syarat mutlak: e dan phi harus coprime
    else:
        return x % phi   # Modulo phi agar kunci privat d selalu positif dalam rentang [1, phi-1]

# [RUMUS: PRIMA] - Uji Bilangan Prima (Metode 6k ± 1)
def is_prime(n):
    # Uji bilangan prima dengan metode 6k ± 1 (diuji sampai akar kuadrat n)
    # Sebagai satpam validasi sistem agar p dan q yang diinput KPU benar-benar prima
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False  # Eliminasi cepat kelipatan 2 dan 3
    i = 5
    while i * i <= n:                          # Cukup cek pembagi sampai sqrt(n)
        if n % i == 0 or n % (i + 2) == 0:     # Cek kandidat prima 6k-1 dan 6k+1
            return False
        i += 6                                 # Lompat 6 angka ke kelompok berikutnya
    return True

# [RUMUS: MOD-POW] - Eksponensiasi Modular Cepat (Square-and-Multiply): (base ^ exp) % mod
def mod_pow(base, exp, mod):
    # Eksponensiasi Modular Cepat (Square-and-Multiply) untuk menghitung (base ^ exp) % mod
    # Di TPS: Enkripsi suara pemilih (C = M^e mod n)
    # Di KPU: Dekripsi suara kotak suara (M = C^d mod n)
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod  # Multiply step jika bit ganjil
        exp = exp >> 1                      # Geser bit biner ke kanan (bagi 2)
        base = (base * base) % mod          # Square step (kuadratkan basis)
    return result

# [RUMUS: GENERATE-KEYS] - Pembangkitan Pasangan Kunci RSA (Publik & Privat)
def generate_keypair(p, q):
    # Pembangkitan Pasangan Kunci RSA untuk KPU (Kunci Publik e & Kunci Privat d)
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Kedua angka p dan q harus prima!")
    elif p == q:
        raise ValueError("Angka p dan q tidak boleh sama!")
    
    # [RUMUS: MODULUS-N] n = p * q
    n = p * q                           # 1. Menghitung Modulus n = p * q

    # [RUMUS: TOTIENT-PHI] φ(n) = (p - 1) * (q - 1)
    phi = (p - 1) * (q - 1)             # 2. Menghitung Euler's Totient phi = (p - 1) * (q - 1)
    
    # [RUMUS: PUBLIC-E] Cari e sedemikian hingga gcd(e, phi) == 1
    e = 3                               # 3. Cari Public Exponent e ganjil yang coprime dengan phi
    while e < phi:
        if gcd(e, phi) == 1:
            break
        e += 1
        
    # [RUMUS: PRIVATE-D] Hitung d sedemikian hingga (d * e) ≡ 1 (mod phi)
    d = mod_inverse(e, phi)             # 4. Cari Private Exponent d sebagai invers e mod phi
    return ((e, n), (d, n), n, phi)     # 5. Return ((e, n), (d, n), n, phi)

# ==========================================
# 2. GUI APPLICATION (Skeuomorphic Simulation)
# ==========================================

class EVotingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem E-Voting Nasional - Physical Machine Simulator")
        self.root.geometry("1100x850")
        self.root.configure(bg="#1e1e1e") # Latar belakang meja kayu/gelap
        
        # State Data
        self.public_key = None
        self.private_key = None
        self.current_ciphertext = None
        self.ballot_box = [] 
        self.photo_images = {} 
        self.current_page = 1
        
        self.candidates = {
            11: "Anies Baswedan - Paslon 1",
            22: "Prabowo Subianto - Paslon 2",
            33: "Ganjar Pranowo - Paslon 3"
        }
        
        self.setup_ui()
        self.show_page(1)
        
    def setup_ui(self):
        # MAIN MACHINE CHASSIS (Logam abu-abu bertekstur)
        self.chassis = ctk.CTkFrame(self.root, fg_color="#3b3b3b", border_width=4, border_color="#1a1a1a", corner_radius=10)
        self.chassis.pack(expand=True, fill='both', padx=20, pady=20)
        
        # HEADER: Papan Nama Kuningan di atas Merah Marun
        self.header_panel = ctk.CTkFrame(self.chassis, fg_color="#5c1010", corner_radius=0, border_width=2, border_color="#1a1a1a")
        self.header_panel.pack(fill='x', pady=(0, 10))
        
        ctk.CTkLabel(self.header_panel, text=" E-VOTING ", 
                     font=ctk.CTkFont(family="Times New Roman", size=26, weight="bold"), 
                     text_color="#d4af37", fg_color="#4a0d0d", corner_radius=5).pack(pady=15, padx=20)
                     
        # INDICATOR LIGHTS PANEL (LEDs)
        self.indicator_panel = ctk.CTkFrame(self.chassis, fg_color="#2b2b2b", height=50, corner_radius=5, border_width=1, border_color="#111111")
        self.indicator_panel.pack(fill='x', padx=30, pady=5)
        
        self.leds = {
            1: {"color": "#ff3333", "label": "1. KUNCI KPU"},
            2: {"color": "#ffcc00", "label": "2. BILIK SUARA"},
            3: {"color": "#33ff33", "label": "3. REKAPITULASI"}
        }
        self.led_buttons = {}
        for step, data in self.leds.items():
            btn = ctk.CTkButton(self.indicator_panel, text=data["label"], font=("Courier", 14, "bold"), fg_color="transparent", text_color="#aaaaaa", hover_color="#333333", border_width=2, border_color="#333333", corner_radius=20, command=lambda p=step: self.show_page(p))
            btn.pack(side='left', expand=True, padx=10, pady=5, fill='both')
            self.led_buttons[step] = btn
            
        # PAGE CONTAINER
        self.page_container = ctk.CTkFrame(self.chassis, fg_color="transparent")
        self.page_container.pack(expand=True, fill='both', padx=15, pady=15)
        
        self.page1 = ctk.CTkFrame(self.page_container, fg_color="transparent")
        self.page2 = ctk.CTkFrame(self.page_container, fg_color="transparent")
        self.page3 = ctk.CTkFrame(self.page_container, fg_color="transparent")
        
        self.setup_page1()
        self.setup_page2()
        self.setup_page3()
        
    def update_leds(self, active_step):
        for step, btn in self.led_buttons.items():
            if step == active_step:
                btn.configure(fg_color=self.leds[step]["color"], text_color="black", border_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color="#aaaaaa", border_color="#333333")
                
    def show_page(self, page_num):
        self.page1.pack_forget()
        self.page2.pack_forget()
        self.page3.pack_forget()
        
        if page_num == 1:
            self.page1.pack(expand=True, fill='both')
        elif page_num == 2:
            self.page2.pack(expand=True, fill='both')
        elif page_num == 3:
            self.page3.pack(expand=True, fill='both')
            
        self.current_page = page_num
        self.update_leds(page_num)

    # -----------------------------------------------------
    # PAGE 1: KPU (Pembangkitan Kunci Mekanis)
    # -----------------------------------------------------
    def setup_page1(self):
        panel_kiri = ctk.CTkFrame(self.page1, fg_color="#444444", border_width=3, border_color="#222222", corner_radius=10)
        panel_kiri.pack(side='left', expand=True, fill='both', padx=(0, 10))
        
        ctk.CTkLabel(panel_kiri, text="PANEL KONTROL PRIMA", font=("Courier", 16, "bold"), text_color="#aaaaaa").pack(pady=15)
        
        def set_p_q(p, q):
            self.entry_p.delete(0, 'end')
            self.entry_p.insert(0, str(p))
            self.entry_q.delete(0, 'end')
            self.entry_q.insert(0, str(q))
            
        # Tombol Fisik Besar untuk Preset
        btn_preset1 = ctk.CTkButton(panel_kiri, text="SET 1: 61, 53", font=("Courier", 18, "bold"), fg_color="#555555", hover_color="#666666", border_width=2, border_color="#222222", height=60, corner_radius=5, command=lambda: set_p_q(61, 53))
        btn_preset1.pack(pady=15, padx=30, fill='x')
        
        btn_preset2 = ctk.CTkButton(panel_kiri, text="SET 2: 157, 173", font=("Courier", 18, "bold"), fg_color="#555555", hover_color="#666666", border_width=2, border_color="#222222", height=60, corner_radius=5, command=lambda: set_p_q(157, 173))
        btn_preset2.pack(pady=15, padx=30, fill='x')
        
        # Kotak Manual Input (Kaca Pelindung)
        manual_frame = ctk.CTkFrame(panel_kiri, fg_color="#333333", border_width=2, border_color="#111111", corner_radius=0)
        manual_frame.pack(pady=20, padx=30, fill='x')
        ctk.CTkLabel(manual_frame, text="MANUAL OVERRIDE", font=("Courier", 12)).pack(pady=5)
        
        input_container = ctk.CTkFrame(manual_frame, fg_color="transparent")
        input_container.pack(pady=10)
        self.entry_p = ctk.CTkEntry(input_container, placeholder_text="P", font=("Courier", 20, "bold"), width=80, justify='center', fg_color="#111111", text_color="#ff3333", border_color="#222")
        self.entry_p.pack(side='left', padx=10)
        self.entry_q = ctk.CTkEntry(input_container, placeholder_text="Q", font=("Courier", 20, "bold"), width=80, justify='center', fg_color="#111111", text_color="#ff3333", border_color="#222")
        self.entry_q.pack(side='left', padx=10)
        
        # Tombol Merah Raksasa
        self.btn_generate = ctk.CTkButton(panel_kiri, text="GENERATE KEYS", font=("Arial Black", 20), fg_color="#cc0000", hover_color="#ff3333", border_width=3, border_color="#4a0000", height=80, corner_radius=40, command=self.generate_keys)
        self.btn_generate.pack(pady=30, padx=20, fill='x')
        
        # Panel Kanan (Layar Monokrom Dot Matrix)
        panel_kanan = ctk.CTkFrame(self.page1, fg_color="#111111", border_width=5, border_color="#222222", corner_radius=10)
        panel_kanan.pack(side='right', expand=True, fill='both', padx=(10, 0))
        
        ctk.CTkLabel(panel_kanan, text="SYSTEM DIAGNOSTICS LOG", font=("Courier", 12, "bold"), text_color="#444444").pack(pady=5)
        self.log_kpu = ctk.CTkTextbox(panel_kanan, fg_color="#000000", text_color="#33ff33", font=ctk.CTkFont(family="Consolas", size=14), border_width=0)
        self.log_kpu.pack(expand=True, fill='both', padx=10, pady=(0, 10))
        self.log_kpu.configure(state="disabled")

    def log_to_kpu(self, message):
        self.log_kpu.configure(state="normal")
        self.log_kpu.insert("end", message + "\n")
        self.log_kpu.see("end")
        self.log_kpu.configure(state="disabled")
        
    def generate_keys(self):
        try:
            p_val = int(self.entry_p.get())
            q_val = int(self.entry_q.get())
            
            self.log_kpu.configure(state="normal")
            self.log_kpu.delete("1.0", "end")
            self.log_kpu.configure(state="disabled")
            
            self.log_to_kpu(f"> TAHAP PEMBANGKITAN KUNCI (KEY GENERATION)")
            self.log_to_kpu(f"1. Memilih dua bilangan prima p dan q:")
            self.log_to_kpu(f"   p = {p_val}, q = {q_val}")
            
            pub_key, priv_key, n, phi = generate_keypair(p_val, q_val)
            self.public_key = pub_key
            self.private_key = priv_key
            
            self.log_to_kpu(f"2. Menghitung Modulus (n):")
            self.log_to_kpu(f"   n = p * q = {p_val} * {q_val} = {n}")
            self.log_to_kpu(f"3. Menghitung Totient/Phi (φ):")
            self.log_to_kpu(f"   φ(n) = (p-1) * (q-1) = {p_val-1} * {q_val-1} = {phi}")
            self.log_to_kpu(f"4. Menentukan Public Exponent (e):")
            self.log_to_kpu(f"   Dipilih e = {pub_key[0]} (dimana gcd(e, φ) = 1)")
            self.log_to_kpu(f"5. Menghitung Private Exponent (d):")
            self.log_to_kpu(f"   d * e ≡ 1 (mod φ) -> d = {priv_key[0]}")
            self.log_to_kpu(f"")
            self.log_to_kpu(f"> HASIL AKHIR KUNCI:")
            self.log_to_kpu(f"  KUNCI PUBLIK (e, n) = ({pub_key[0]}, {n})")
            self.log_to_kpu(f"  KUNCI PRIVAT (d, n) = ({priv_key[0]}, {n})")
            
            self.lbl_pub_key.configure(text=f"STATUS KUNCI: ({self.public_key[0]}, {self.public_key[1]})", text_color="#33ff33")
            
            messagebox.showinfo("Hardware Ready", f"Mesin Kunci KPU berhasil memverifikasi kunci.\nMenuju ke Bilik Suara.")
            self.show_page(2)
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Sistem Error: {str(e)}")

    # -----------------------------------------------------
    # PAGE 2: TPS (Bilik Suara Skeuomorphic)
    # -----------------------------------------------------
    def setup_page2(self):
        top_bar = ctk.CTkFrame(self.page2, fg_color="#333333", height=40, border_width=2, border_color="#222")
        top_bar.pack(fill='x', pady=(0, 10))
        
        self.lbl_pub_key = ctk.CTkLabel(top_bar, text="STATUS KUNCI: [OFFLINE]", text_color="#ff3333", font=("Courier", 14, "bold"))
        self.lbl_pub_key.pack(pady=5)
        
        cand_frame = ctk.CTkFrame(self.page2, fg_color="transparent")
        cand_frame.pack(fill='x', expand=True, pady=10)
        
        self.selected_cand = tk.IntVar(value=0)
        self.card_frames = {}
        
        for cand_id, cand_name in self.candidates.items():
            container = ctk.CTkFrame(cand_frame, fg_color="transparent")
            container.pack(side='left', expand=True, padx=15, pady=10)
            
            img_obj = None
            img_filename = f"paslon{list(self.candidates.keys()).index(cand_id)+1}.jpg"
            img_path = os.path.join(ASSETS_DIR, img_filename)
            if not os.path.exists(img_path):
                img_path = os.path.join(BASE_DIR, img_filename)
            if os.path.exists(img_path) and HAS_PIL:
                try:
                    pil_img = Image.open(img_path)
                    pil_img = ImageOps.pad(pil_img, (275, 350), color='#1e1e1e')
                    img_obj = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(275, 350))
                    self.photo_images[cand_id] = img_obj
                except Exception:
                    pass
                    
            if img_obj:
                btn_select = ctk.CTkButton(container, image=img_obj, text="", fg_color="transparent", hover_color="#333333", border_width=4, border_color="#1a1a1a", corner_radius=10, command=lambda cid=cand_id: self.select_candidate(cid))
                btn_select.pack(pady=5)
            else:
                btn_select = ctk.CTkButton(container, text="[FOTO PASLON]", font=("Arial Black", 14), fg_color="#cccccc", text_color="black", hover_color="#aaaaaa", border_width=4, border_color="#1a1a1a", corner_radius=10, height=350, width=275, command=lambda cid=cand_id: self.select_candidate(cid))
                btn_select.pack(pady=5)
                
            ctk.CTkLabel(container, text=cand_name.upper(), font=ctk.CTkFont(family="Arial Black", size=14, weight="bold")).pack(pady=5)
            
            self.card_frames[cand_id] = btn_select
            
        bottom_frame = ctk.CTkFrame(self.page2, fg_color="transparent")
        bottom_frame.pack(fill='x', pady=5)
        
        # Tombol Tuas Konfirmasi
        lever_frame = ctk.CTkFrame(bottom_frame, fg_color="#333333", border_width=3, border_color="#222")
        lever_frame.pack(fill='x', pady=5, padx=50)
        
        self.btn_send = ctk.CTkButton(lever_frame, text="CONFIRM VOTE", height=50, corner_radius=5, font=("Arial Black", 18), state="disabled", fg_color="#444444", text_color="#888888", border_width=2, border_color="#222", command=self.send_vote)
        self.btn_send.pack(pady=10, padx=20, fill='x')
        
        # Log Screen Bawah
        self.log_tps = ctk.CTkTextbox(bottom_frame, height=200, fg_color="#0a1f0a", text_color="#33ff33", font=ctk.CTkFont(family="Consolas", size=16), border_width=2, border_color="#222")
        self.log_tps.pack(expand=True, fill='both', padx=50, pady=(10, 20))
        self.log_tps.configure(state="disabled")

    def select_candidate(self, cand_id):
        if not self.public_key:
            messagebox.showwarning("Akses Ditolak", "Mesin KPU belum diaktifkan!")
            return
            
        self.selected_cand.set(cand_id)
        for cid, btn in self.card_frames.items():
            if cid == cand_id:
                btn.configure(border_color="#33ff33") # Indikator hijau aktif
            else:
                btn.configure(border_color="#1a1a1a")
        self.encrypt_vote()

    def log_to_tps(self, message):
        self.log_tps.configure(state="normal")
        self.log_tps.insert("end", message + "\n")
        self.log_tps.see("end")
        self.log_tps.configure(state="disabled")

    def encrypt_vote(self):
        m = self.selected_cand.get()
        if m == 0 or not self.public_key: return
            
        self.log_tps.configure(state="normal")
        self.log_tps.delete("1.0", "end")
        self.log_tps.configure(state="disabled")
        
        e, n = self.public_key
        self.log_to_tps(f"> TAHAP ENKRIPSI (ENCRYPTION)")
        self.log_to_tps(f"Data Suara (Plaintext M): {m}")
        self.log_to_tps(f"Kunci Publik yang digunakan: e={e}, n={n}")
        self.log_to_tps(f"Rumus: C = M^e mod n")
        
        # [RUMUS: ENKRIPSI] Enkripsi Suara Pemilih: C = M^e mod n
        c = mod_pow(m, e, n)
        self.current_ciphertext = c
        
        self.log_to_tps(f"Proses Perhitungan:")
        self.log_to_tps(f"C = {m}^{e} mod {n}")
        self.log_to_tps(f"C = {c}")
        self.log_to_tps(f"")
        self.log_to_tps(f"VOTE ANONYMIZED. DATA TERENKRIPSI. READY TO CONFIRM.")
        
        self.btn_send.configure(state="normal", fg_color="#cccccc", text_color="black", hover_color="#ffffff")

    def send_vote(self):
        if self.current_ciphertext is None: return
            
        vote_id = "VOTE-" + str(uuid.uuid4())[:6].upper()
        self.ballot_box.append({'id': vote_id, 'ciphertext': self.current_ciphertext})
        
        # Reset TPS
        self.current_ciphertext = None
        self.selected_cand.set(0)
        for cid, btn in self.card_frames.items():
            btn.configure(border_color="#1a1a1a")
            
        self.btn_send.configure(state="disabled", fg_color="#444444", text_color="#888888")
        
        self.log_tps.configure(state="normal")
        self.log_tps.delete("1.0", "end")
        self.log_tps.insert("end", "BALLOT DROPPED SECURELY. RESETTING MACHINE...\n")
        self.log_tps.configure(state="disabled")
        
        # Struk Printer (Tab 3)
        self.audit_log.configure(state="normal")
        self.audit_log.insert("end", f"------------------------\n")
        self.audit_log.insert("end", f"RECEIPT: {vote_id}\n")
        self.audit_log.insert("end", f"STATUS:  SECURED\n")
        self.audit_log.insert("end", f"------------------------\n")
        self.audit_log.see("end")
        self.audit_log.configure(state="disabled")
        
        messagebox.showinfo("Suara Terkirim", "Tuas ditarik! Suara masuk ke kotak secara mekanis.")
        self.show_page(3)

    # -----------------------------------------------------
    # PAGE 3: Kotak Suara & Rekapitulasi (Mesin Audit)
    # -----------------------------------------------------
    def setup_page3(self):
        cols_frame = ctk.CTkFrame(self.page3, fg_color="transparent")
        cols_frame.pack(expand=True, fill='both', pady=10)
        
        # Kiri: Printer Struk Termal Kuno
        left_col = ctk.CTkFrame(cols_frame, fg_color="#bbbbbb", corner_radius=0, border_width=4, border_color="#888888")
        left_col.pack(side='left', expand=True, fill='both', padx=(0, 10))
        
        ctk.CTkLabel(left_col, text="RECEIPT PRINTER LOG", font=("Courier", 14, "bold"), text_color="black").pack(pady=10)
        
        self.audit_log = ctk.CTkTextbox(left_col, fg_color="#ffffff", text_color="#111111", font=ctk.CTkFont(family="Courier", size=14), corner_radius=0, border_width=0)
        self.audit_log.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        self.audit_log.configure(state="disabled")
        
        # Kanan: LED Dot-Matrix Display & Kunci Putar
        right_col = ctk.CTkFrame(cols_frame, fg_color="transparent")
        right_col.pack(side='right', expand=True, fill='both', padx=(10, 0))
        
        chart_card = ctk.CTkFrame(right_col, fg_color="#111111", corner_radius=10, border_width=4, border_color="#222")
        chart_card.pack(expand=True, fill='both', pady=(0, 10))
        
        ctk.CTkLabel(chart_card, text="LIVE TABULATION DISPLAY", font=("Courier", 16, "bold"), text_color="#ffcc00").pack(pady=10)
        self.chart_canvas = tk.Canvas(chart_card, bg='#000000', highlightthickness=0)
        self.chart_canvas.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        log_card = ctk.CTkFrame(right_col, fg_color="#111111", corner_radius=10, border_width=4, border_color="#222")
        log_card.pack(expand=True, fill='both')
        
        ctk.CTkLabel(log_card, text="DECRYPTION AUDIT LOG", font=("Courier", 12, "bold"), text_color="#aaaaaa").pack(pady=5)
        self.log_rekap = ctk.CTkTextbox(log_card, height=120, fg_color="#000000", text_color="#ff9900", font=ctk.CTkFont(family="Consolas", size=12), border_width=0)
        self.log_rekap.pack(expand=True, fill='both', padx=15, pady=(0, 15))
        self.log_rekap.configure(state="disabled")
        
        # Tombol Kunci Fisik
        bottom_frame = ctk.CTkFrame(self.page3, fg_color="#444444", border_width=3, border_color="#222")
        bottom_frame.pack(fill='x', pady=10)
        
        ctk.CTkButton(bottom_frame, text="KOTAK SUARA & REKAPITULASI", font=("Arial Black", 16), height=60, corner_radius=5, fg_color="#d4af37", text_color="black", hover_color="#ffd700", command=self.recapitulate).pack(pady=15, padx=50, fill='x')
        
    def log_to_rekap(self, message):
        self.log_rekap.configure(state="normal")
        self.log_rekap.insert("end", message + "\n")
        self.log_rekap.see("end")
        self.log_rekap.configure(state="disabled")
            
    def recapitulate(self):
        if not self.private_key:
            messagebox.showwarning("Akses Ditolak", "Kunci fisik KPU tidak terdeteksi di mesin!")
            return
            
        if not self.ballot_box:
            messagebox.showinfo("Status", "Kotak suara kosong. Tidak ada tiket untuk direkap.")
            return
            
        self.log_rekap.configure(state="normal")
        self.log_rekap.delete("1.0", "end")
        self.log_rekap.configure(state="disabled")
        
        d, n = self.private_key
        self.log_to_rekap(f">> MASTER KEY INSERTED")
        self.log_to_rekap(f"Kunci Privat (d, n) = ({d}, {n})")
        self.log_to_rekap(f">> INITIATING DECRYPTION (Rumus: M = C^d mod n)\n")
        
        results = {cand_id: 0 for cand_id in self.candidates.keys()}
        
        for idx, vote in enumerate(self.ballot_box):
            c = vote['ciphertext']
            
            self.log_to_rekap(f"--- VOTE {idx+1} DECRYPT ---")
            self.log_to_rekap(f"Ciphertext (C) = {c}")
            self.log_to_rekap(f"Hitung: M = {c}^{d} mod {n}")
            
            # [RUMUS: DEKRIPSI] Dekripsi Suara Kotak Suara: M = C^d mod n
            m = mod_pow(c, d, n)
            
            if m in results:
                results[m] += 1
                self.log_to_rekap(f"Plaintext (M)  = {m} (VALID PASS)\n")
            else:
                self.log_to_rekap(f"Plaintext (M)  = {m} (INVALID FAIL)\n")
                
        self.draw_bar_chart(results)
        
    def draw_bar_chart(self, results):
        self.chart_canvas.delete("all")
        self.root.update_idletasks() 
        
        width = self.chart_canvas.winfo_width()
        height = self.chart_canvas.winfo_height()
        
        if width <= 1: width = 400
        if height <= 1: height = 250
            
        max_votes = max(results.values()) if results else 0
        if max_votes == 0:
            self.chart_canvas.create_text(width/2, height/2, text="NO DATA AVAILABLE", fill="#ff0000", font=('Courier', 16, 'bold'))
            return
            
        num_bars = len(results)
        bar_width = width / (num_bars * 2.5)
        spacing = (width - (num_bars * bar_width)) / (num_bars + 1)
        
        x = spacing
        for i, (cand_id, count) in enumerate(results.items()):
            cand_name = self.candidates.get(cand_id, "Unknown").split("-")[0].strip().upper()
            bar_height = (count / max_votes) * (height - 80)
            if bar_height == 0 and count > 0: bar_height = 10
                
            y_bottom = height - 30
            y_top = y_bottom - bar_height
            x_left = x
            x_right = x + bar_width
            
            # Glowing LED Bar Simulation
            self.chart_canvas.create_rectangle(x_left-2, y_top-2, x_right+2, y_bottom+2, fill='#ff6600', outline='')
            self.chart_canvas.create_rectangle(x_left, y_top, x_right, y_bottom, fill='#ffcc00', outline='')
            
            self.chart_canvas.create_text(x + bar_width/2, height - 15, text=cand_name, fill="#aaaaaa", font=("Courier", 10, "bold"))
            self.chart_canvas.create_text(x + bar_width/2, y_top - 15, text=f"{count}", fill="#ffcc00", font=("Courier", 14, "bold"))
            
            x += bar_width + spacing

if __name__ == "__main__":
    root = ctk.CTk()
    app = EVotingApp(root)
    root.mainloop()
