import numpy as np
import os
import shutil
import time
import threading
import customtkinter as ctk

# ==========================================
# 1. CRYPTO ENGINE (Matrix Math)
# ==========================================
K = np.array([
    [5,2,1],
    [1,3,2],
    [4,1,2]
])
K_inv = np.linalg.inv(K)
xor_key = 23

def text_to_matrix(text):
    ascii_vals = [ord(c) for c in text]
    while len(ascii_vals) % 3 != 0:
        ascii_vals.append(0)
    return np.array(ascii_vals).reshape(-1,3)

def matrix_to_text(matrix):
    chars = []
    for row in matrix:
        for val in row:
            val = int(round(val))
            if val != 0:
                chars.append(chr(val))
    return "".join(chars)

def encrypt(text):
    M = text_to_matrix(text)
    step1 = np.dot(M, K)
    step2 = np.rot90(step1)
    return step2.astype(int) ^ xor_key

def encrypt_file(input_file, output_file):
    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        data = f.read()
    if not data: return
    cipher = encrypt(data)
    np.savetxt(output_file, cipher, fmt='%d')


# ==========================================
# 2. THE GUI APPLICATION
# ==========================================
class RansomwareSimulator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Ransomware Simulator & Defense Tool")
        self.geometry("800x500")
        ctk.set_appearance_mode("dark")  # Dark mode for that cyber vibe
        ctk.set_default_color_theme("blue")

        # --- Directories ---
        self.target_dir = "Ransomware_Test"
        self.backup_dir = "Secure_Backup"
        self.setup_test_environment()

        # --- UI Layout ---
        # Left Panel (Controls)
        self.control_frame = ctk.CTkFrame(self, width=250, corner_radius=15)
        self.control_frame.pack(side="left", fill="y", padx=20, pady=20)

        self.lbl_title = ctk.CTkLabel(self.control_frame, text="CONTROL PANEL", font=("Roboto", 18, "bold"))
        self.lbl_title.pack(pady=(20, 30))

        self.btn_backup = ctk.CTkButton(self.control_frame, text="1. Secure Backup (Defense)", fg_color="#28a745", hover_color="#218838", command=self.run_backup)
        self.btn_backup.pack(pady=10, padx=20, fill="x")

        self.btn_attack = ctk.CTkButton(self.control_frame, text="2. Launch Attack (Red Team)", fg_color="#dc3545", hover_color="#c82333", command=self.run_attack)
        self.btn_attack.pack(pady=10, padx=20, fill="x")

        self.btn_recover = ctk.CTkButton(self.control_frame, text="3. Incident Response (Blue Team)", fg_color="#007bff", hover_color="#0069d9", command=self.run_defense)
        self.btn_recover.pack(pady=10, padx=20, fill="x")
        
        self.btn_reset = ctk.CTkButton(self.control_frame, text="Reset Test Folder", fg_color="gray", hover_color="darkgray", command=self.setup_test_environment)
        self.btn_reset.pack(side="bottom", pady=20, padx=20, fill="x")

        # Right Panel (Logs)
        self.log_frame = ctk.CTkFrame(self, corner_radius=15)
        self.log_frame.pack(side="right", fill="both", expand=True, padx=(0, 20), pady=20)

        self.lbl_log = ctk.CTkLabel(self.log_frame, text="SYSTEM LOGS", font=("Roboto", 16, "bold"))
        self.lbl_log.pack(pady=(10, 0))

        self.textbox = ctk.CTkTextbox(self.log_frame, font=("Consolas", 12), state="disabled", fg_color="#1e1e1e", text_color="#00ff00")
        self.textbox.pack(padx=15, pady=15, fill="both", expand=True)

        self.log_message("System Initialized. Ready for simulation.")
        self.log_message(f"Target Directory: ./{self.target_dir}")

    # --- Helper Functions ---
    def log_message(self, message):
        """Prints text to the GUI console"""
        self.textbox.configure(state="normal")
        self.textbox.insert("end", message + "\n")
        self.textbox.see("end")  # Auto-scroll to bottom
        self.textbox.configure(state="disabled")

    def setup_test_environment(self):
        """Creates fake files to be encrypted"""
        if not os.path.exists(self.target_dir):
            os.makedirs(self.target_dir)
        
        # Create 3 dummy files
        for i in range(1, 4):
            with open(os.path.join(self.target_dir, f"financial_data_{i}.txt"), "w") as f:
                f.write(f"CONFIDENTIAL DATA REPORT #{i}\nRevenue: $1,000,000\nStatus: Secure")
        
        # Try to log to UI if it's already built
        try:
            self.log_message("\n[*] Test folder reset with 3 dummy files.")
        except AttributeError:
            pass # UI not built yet during init

    # --- Threading Wrappers (Keeps UI from freezing) ---
    def run_backup(self):
        threading.Thread(target=self._backup_logic, daemon=True).start()

    def run_attack(self):
        threading.Thread(target=self._attack_logic, daemon=True).start()

    def run_defense(self):
        threading.Thread(target=self._defense_logic, daemon=True).start()

    # --- Core Logic Functions ---
    def _backup_logic(self):
        self.log_message("\n[+] Creating secure backup...")
        if os.path.exists(self.backup_dir):
            shutil.rmtree(self.backup_dir)
        shutil.copytree(self.target_dir, self.backup_dir)
        self.log_message("[+] Backup complete. Data is safely stored.")

    def _attack_logic(self):
        self.log_message(f"\n[!] WARNING: Initiating ransomware attack...")
        encrypted_count = 0
        
        for filename in os.listdir(self.target_dir):
            file_path = os.path.join(self.target_dir, filename)
            
            if os.path.isfile(file_path) and not filename.endswith('.enc') and filename != "RANSOM_NOTE.txt":
                enc_path = file_path + ".enc"
                
                encrypt_file(file_path, enc_path)
                os.remove(file_path)
                
                self.log_message(f"[-] Encrypted & Locked: {filename}")
                encrypted_count += 1
                time.sleep(0.5) # Fake delay for visual effect

        if encrypted_count > 0:
            note_path = os.path.join(self.target_dir, "RANSOM_NOTE.txt")
            with open(note_path, "w") as note:
                note.write("YOUR FILES ARE ENCRYPTED.\nPay 1 Bitcoin to recover.")
            self.log_message("[!] Attack complete. Ransom note dropped.")
        else:
            self.log_message("[!] No vulnerable files found.")

    def _defense_logic(self):
        self.log_message("\n[*] DEFENSE SYSTEM ACTIVATED...")
        time.sleep(1)
        
        # Detection
        enc_files = [f for f in os.listdir(self.target_dir) if f.endswith('.enc')]
        if len(enc_files) > 0:
            self.log_message(f"[!] THREAT DETECTED: {len(enc_files)} encrypted files found.")
            self.log_message("[*] Initiating Incident Response...")
            
            # Containment
            for filename in os.listdir(self.target_dir):
                file_path = os.path.join(self.target_dir, filename)
                os.remove(file_path)
                self.log_message(f"    Cleaned compromised file: {filename}")
                time.sleep(0.2)
                
            # Restoration
            if os.path.exists(self.backup_dir):
                self.log_message("\n[+] Restoring files from secure backup...")
                for filename in os.listdir(self.backup_dir):
                    src = os.path.join(self.backup_dir, filename)
                    dst = os.path.join(self.target_dir, filename)
                    shutil.copy2(src, dst)
                    self.log_message(f"    Restored: {filename}")
                    time.sleep(0.2)
                self.log_message("\n[+] RECOVERY SUCCESSFUL! Operations resumed.")
            else:
                self.log_message("\n[-] CRITICAL FAILURE: Backup not found. Data lost.")
        else:
            self.log_message("[+] Directory looks secure. No threats detected.")

# ==========================================
# Run Application
# ==========================================
if __name__ == "__main__":
    app = RansomwareSimulator()
    app.mainloop()