# Ransomware Simulator & Defense Tool

> An educational desktop application that demonstrates cybersecurity concepts including ransomware attacks, backup strategies, and incident response procedures using a visual, interactive GUI.

## 📋 Overview

This project is a **Windows desktop application** built with Python that simulates real-world ransomware attacks and defense mechanisms. It provides three core workflows representing different cybersecurity roles:

- **🛡️ Defense (Blue Team)**: Create secure backups of critical data
- **🔴 Attack (Red Team)**: Execute simulated ransomware encryption
- **🔧 Incident Response (Blue Team)**: Detect threats and recover from attacks

The tool uses matrix-based cryptography for file encryption and demonstrates the importance of backup systems and incident response procedures in modern cybersecurity.

## ✨ Features

### 1. **Crypto Engine**
- Matrix-based encryption algorithm using NumPy
- Three-dimensional matrix transformation with key matrix multiplication
- XOR bitwise operations for additional security layer
- Converts text to encrypted numeric matrices

### 2. **Backup & Restore System**
- Create secure backups of critical files
- Separate backup directory for isolated storage
- One-click restoration of compromised files

### 3. **Attack Simulation**
- Encrypt files with `.enc` extension
- Remove original files after encryption
- Generate ransom notes (for educational purposes)
- Visual logging of each encrypted file

### 4. **Incident Response**
- Automatic threat detection (identifies `.enc` files)
- Containment procedures (removes compromised files)
- Full restoration from backup
- Step-by-step logging of recovery process

### 5. **User-Friendly GUI**
- Dark-themed interface with blue accent colors
- Real-time system logs panel
- Color-coded buttons (green for defense, red for attack, blue for response)
- Threading to prevent UI freezing during operations

## 🔧 Technology Stack

- **Python 3.x**
- **customtkinter** - Modern GUI framework
- **NumPy** - Matrix mathematics for encryption
- **PyInstaller** - Packaged as standalone Windows executable
- **Threading** - Asynchronous operations

## 📦 Project Structure

```
ExperimentX/
├── app.py                 # Main application source code
├── app.spec              # PyInstaller configuration
├── README.md             # This file
├── build/                # PyInstaller build artifacts
└── dist/                 # Compiled executable distribution
```

## 🚀 Getting Started

### Prerequisites

- Windows OS (application compiled for Windows)
- Python 3.7+ (if running from source)
- Required packages: `numpy`, `customtkinter`

### Installation

#### Option 1: Run Compiled Executable
```bash
# Navigate to the dist folder
cd dist/
# Run the executable
app.exe
```

#### Option 2: Run from Source
```bash
# Install dependencies
pip install numpy customtkinter

# Run the application
python app.py
```

## 📖 Usage Guide

### Step 1: Secure Backup (Defense)
1. Click **"1. Secure Backup (Defense)"** button
2. Watch as files from `Ransomware_Test/` are copied to `Secure_Backup/`
3. System logs will confirm backup completion

### Step 2: Launch Attack (Red Team)
1. Click **"2. Launch Attack (Red Team)"** button
2. Observe files being encrypted (`.enc` files created)
3. Original files are removed
4. A ransom note is generated in the target directory
5. System logs display each encrypted file

### Step 3: Incident Response (Blue Team)
1. Click **"3. Incident Response (Blue Team)"** button
2. System detects encrypted files as threats
3. Compromised files are removed (containment)
4. Files are restored from backup
5. Full recovery is logged in real-time

### Reset Test Environment
- Click **"Reset Test Folder"** button to recreate the test files and start over

## 🔐 Encryption Algorithm

The encryption engine uses:

1. **Text-to-Matrix Conversion**: Convert plaintext to ASCII values in a 3-column matrix
2. **Matrix Multiplication**: Multiply by a predefined key matrix (K)
3. **Rotation**: Apply 90-degree rotation to the result
4. **XOR Operation**: XOR the result with key value (23)
5. **Integer Encoding**: Convert to encrypted integer matrix

**Example Flow:**
```
Input Text → ASCII Matrix → Dot Product (K) → Rotation → XOR → Encrypted Output
```

Decryption would reverse these operations using the inverse key matrix.

## 🎓 Educational Value

This tool teaches:

- **Cryptography Basics**: Matrix-based encryption techniques
- **Backup Strategies**: Importance of redundancy and data protection
- **Incident Response**: Structured approach to threat detection and recovery
- **Cybersecurity Workflows**: Blue Team vs. Red Team perspectives
- **System Administration**: File management and batch operations

## ⚠️ Disclaimer

This application is for **educational purposes only**. It:
- Uses a simplified encryption algorithm (not cryptographically secure)
- Operates on test files only
- Is designed to teach cybersecurity concepts
- Should NOT be used for actual data encryption or malicious activities

## 🛠️ Building the Executable

To rebuild the `.exe` from source:

```bash
# Install PyInstaller
pip install pyinstaller

# Build using the spec file
pyinstaller app.spec
```

The compiled executable will be in the `dist/` folder.

## 📝 Technical Details

### Threading
All operations run on separate threads to keep the UI responsive:
- `run_backup()` → `_backup_logic()`
- `run_attack()` → `_attack_logic()`
- `run_defense()` → `_defense_logic()`

### File Structure
- **Test Directory**: `Ransomware_Test/` contains 3 dummy files with financial data
- **Backup Directory**: `Secure_Backup/` stores clean copies
- **Encrypted Files**: Original files replaced with `.enc` numeric matrices
- **Ransom Note**: `RANSOM_NOTE.txt` created during attack simulation

## 🎯 Use Cases

- **Cybersecurity Education**: Teaching incident response procedures
- **Security Awareness Training**: Demonstrating ransomware impact
- **Backup Strategy Validation**: Testing restore procedures
- **Team Training**: Simulating red team attacks for blue team response

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Suggestions for improvements:
- Add more sophisticated encryption algorithms
- Implement permission-based file access control
- Add network simulation features
- Create detailed incident report generation

## 📧 Support

For questions or issues related to this educational tool, please refer to the code comments and inline documentation.

---

**Remember**: This tool demonstrates why proper backups and incident response procedures are critical in modern cybersecurity. Always maintain secure, offline backups of critical data.
