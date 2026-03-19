import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import re
import pyperclip
from datetime import datetime

class CipherTool:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Cipher Encryption Tool")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f2f5')
        
        # Tema warna
        self.colors = {
            'bg': '#f0f2f5',
            'card': '#ffffff',
            'primary': '#4a90e2',
            'secondary': '#7b68ee',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'text': '#333333',
            'text_light': '#6c757d'
        }
        
        # Variabel untuk dark mode
        self.dark_mode = False
        
        # History enkripsi
        self.history = []
        
        # Setup UI
        self.setup_ui()
        
        # Bind events
        self.algorithm_var.trace('w', self.on_algorithm_change)
    
    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_frame)
        
        # Content frame
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill='both', expand=True, pady=(20, 0))
        
        # Left panel - Input
        self.create_input_panel(content_frame)
        
        # Right panel - Output
        self.create_output_panel(content_frame)
        
        # Bottom panel - Actions
        self.create_action_panel(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
        
        # History panel
        self.create_history_panel(main_frame)
    
    def create_header(self, parent):
        header_frame = tk.Frame(parent, bg=self.colors['card'], relief='flat', bd=0)
        header_frame.pack(fill='x', pady=(0, 10))
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="🔐 Cipher Encryption & Decryption Tool",
            font=('Segoe UI', 24, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['card']
        )
        title_label.pack(pady=20)
        
        # Dark mode toggle
        toggle_frame = tk.Frame(header_frame, bg=self.colors['card'])
        toggle_frame.pack(pady=(0, 10))
        
        tk.Label(
            toggle_frame,
            text="🌙 Dark Mode:",
            font=('Segoe UI', 10),
            bg=self.colors['card'],
            fg=self.colors['text']
        ).pack(side='left', padx=(0, 10))
        
        self.dark_mode_var = tk.BooleanVar()
        dark_mode_check = tk.Checkbutton(
            toggle_frame,
            variable=self.dark_mode_var,
            command=self.toggle_dark_mode,
            bg=self.colors['card'],
            activebackground=self.colors['card']
        )
        dark_mode_check.pack(side='left')
    
    def create_input_panel(self, parent):
        input_frame = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=1)
        input_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Input header
        input_header = tk.Label(
            input_frame,
            text="📝 Input",
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['card']
        )
        input_header.pack(pady=(15, 10))
        
        # Algorithm selection
        algo_frame = tk.Frame(input_frame, bg=self.colors['card'])
        algo_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        tk.Label(
            algo_frame,
            text="Algoritma Cipher:",
            font=('Segoe UI', 11, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        self.algorithm_var = tk.StringVar(value="Caesar Cipher")
        algorithm_combo = ttk.Combobox(
            algo_frame,
            textvariable=self.algorithm_var,
            values=["Caesar Cipher", "Vigenère Cipher", "Plaintext"],
            state="readonly",
            font=('Segoe UI', 10),
            width=25
        )
        algorithm_combo.pack(fill='x', pady=(5, 0))
        
        # Key input
        key_frame = tk.Frame(input_frame, bg=self.colors['card'])
        key_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        self.key_label = tk.Label(
            key_frame,
            text="Kunci (Shift):",
            font=('Segoe UI', 11, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        self.key_label.pack(anchor='w')
        
        self.key_var = tk.StringVar()
        self.key_entry = tk.Entry(
            key_frame,
            textvariable=self.key_var,
            font=('Segoe UI', 10),
            relief='solid',
            bd=1
        )
        self.key_entry.pack(fill='x', pady=(5, 0))
        
        # Text input
        text_frame = tk.Frame(input_frame, bg=self.colors['card'])
        text_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        tk.Label(
            text_frame,
            text="Teks Input:",
            font=('Segoe UI', 11, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        self.input_text = scrolledtext.ScrolledText(
            text_frame,
            height=10,
            font=('Consolas', 10),
            relief='solid',
            bd=1,
            wrap='word'
        )
        self.input_text.pack(fill='both', expand=True, pady=(5, 0))
    
    def create_output_panel(self, parent):
        output_frame = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=1)
        output_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        # Output header
        output_header = tk.Label(
            output_frame,
            text="📤 Output",
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['secondary'],
            bg=self.colors['card']
        )
        output_header.pack(pady=(15, 10))
        
        # Output info
        self.output_info = tk.Label(
            output_frame,
            text="Hasil akan muncul di sini...",
            font=('Segoe UI', 10),
            fg=self.colors['text_light'],
            bg=self.colors['card']
        )
        self.output_info.pack(pady=(0, 10))
        
        # Text output
        text_frame = tk.Frame(output_frame, bg=self.colors['card'])
        text_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        self.output_text = scrolledtext.ScrolledText(
            text_frame,
            height=12,
            font=('Consolas', 10),
            relief='solid',
            bd=1,
            wrap='word',
            state='disabled'
        )
        self.output_text.pack(fill='both', expand=True)
        
        # Copy button
        copy_btn = tk.Button(
            text_frame,
            text="📋 Copy to Clipboard",
            command=self.copy_to_clipboard,
            font=('Segoe UI', 10),
            bg=self.colors['secondary'],
            fg='white',
            relief='flat',
            padx=20,
            pady=5
        )
        copy_btn.pack(pady=(10, 0))
    
    def create_action_panel(self, parent):
        action_frame = tk.Frame(parent, bg=self.colors['bg'])
        action_frame.pack(fill='x', pady=(20, 0))
        
        # Action buttons
        btn_frame = tk.Frame(action_frame, bg=self.colors['bg'])
        btn_frame.pack()
        
        # Encrypt button
        encrypt_btn = tk.Button(
            btn_frame,
            text="🔒 Enkripsi",
            command=self.encrypt_text,
            font=('Segoe UI', 12, 'bold'),
            bg=self.colors['success'],
            fg='white',
            relief='flat',
            padx=30,
            pady=10,
            width=12
        )
        encrypt_btn.pack(side='left', padx=10)
        
        # Decrypt button
        decrypt_btn = tk.Button(
            btn_frame,
            text="🔓 Dekripsi",
            command=self.decrypt_text,
            font=('Segoe UI', 12, 'bold'),
            bg=self.colors['warning'],
            fg='white',
            relief='flat',
            padx=30,
            pady=10,
            width=12
        )
        decrypt_btn.pack(side='left', padx=10)
        
        # Clear button
        clear_btn = tk.Button(
            btn_frame,
            text="🗑️ Clear",
            command=self.clear_form,
            font=('Segoe UI', 12, 'bold'),
            bg=self.colors['danger'],
            fg='white',
            relief='flat',
            padx=30,
            pady=10,
            width=12
        )
        clear_btn.pack(side='left', padx=10)
    
    def create_status_bar(self, parent):
        status_frame = tk.Frame(parent, bg=self.colors['card'], relief='sunken', bd=1)
        status_frame.pack(fill='x', pady=(20, 0))
        
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        
        self.status_label = tk.Label(
            status_frame,
            textvariable=self.status_var,
            font=('Segoe UI', 9),
            bg=self.colors['card'],
            fg=self.colors['text'],
            anchor='w'
        )
        self.status_label.pack(side='left', padx=10, pady=5)
        
        # Time label
        self.time_label = tk.Label(
            status_frame,
            text=datetime.now().strftime("%H:%M:%S"),
            font=('Segoe UI', 9),
            bg=self.colors['card'],
            fg=self.colors['text_light']
        )
        self.time_label.pack(side='right', padx=10, pady=5)
        
        # Update time
        self.update_time()
    
    def create_history_panel(self, parent):
        # History button
        history_btn = tk.Button(
            parent,
            text="📜 Show History",
            command=self.show_history,
            font=('Segoe UI', 10),
            bg=self.colors['primary'],
            fg='white',
            relief='flat',
            padx=20,
            pady=5
        )
        history_btn.pack(pady=(10, 0))
    
    def on_algorithm_change(self, *args):
        """Update UI berdasarkan algoritma yang dipilih"""
        algorithm = self.algorithm_var.get()
        
        if algorithm == "Caesar Cipher":
            self.key_label.config(text="Kunci (Shift - Angka):")
            self.key_entry.config(state='normal')
        elif algorithm == "Vigenère Cipher":
            self.key_label.config(text="Kunci (Kata Kunci - String):")
            self.key_entry.config(state='normal')
        else:  # Plaintext
            self.key_label.config(text="Kunci (Tidak diperlukan):")
            self.key_entry.config(state='disabled')
    
    def validate_input(self):
        """Validasi input berdasarkan algoritma"""
        algorithm = self.algorithm_var.get()
        key = self.key_var.get().strip()
        text = self.input_text.get("1.0", tk.END).strip()
        
        if not text:
            self.update_status("Error: Teks input kosong!", "error")
            return False
        
        if algorithm == "Caesar Cipher":
            if not key:
                self.update_status("Error: Kunci Caesar tidak boleh kosong!", "error")
                return False
            try:
                int(key)
            except ValueError:
                self.update_status("Error: Kunci Caesar harus berupa angka!", "error")
                return False
        
        elif algorithm == "Vigenère Cipher":
            if not key:
                self.update_status("Error: Kunci Vigenère tidak boleh kosong!", "error")
                return False
            if not key.isalpha():
                self.update_status("Error: Kunci Vigenère hanya boleh berisi huruf!", "error")
                return False
        
        return True
    
    def encrypt_caesar(self, text, shift):
        """Enkripsi Caesar Cipher"""
        result = ""
        shift = int(shift) % 26
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            else:
                result += char
        
        return result
    
    def decrypt_caesar(self, text, shift):
        """Dekripsi Caesar Cipher"""
        return self.encrypt_caesar(text, -int(shift))
    
    def encrypt_vigenere(self, text, key):
        """Enkripsi Vigenère Cipher"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                key_char = key[key_index % len(key)]
                shift = ord(key_char) - 65
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        
        return result
    
    def decrypt_vigenere(self, text, key):
        """Dekripsi Vigenère Cipher"""
        result = ""
        key = key.upper()
        key_index = 0
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                key_char = key[key_index % len(key)]
                shift = ord(key_char) - 65
                result += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
                key_index += 1
            else:
                result += char
        
        return result
    
    def encrypt_text(self):
        """Enkripsi teks berdasarkan algoritma yang dipilih"""
        if not self.validate_input():
            return
        
        algorithm = self.algorithm_var.get()
        key = self.key_var.get().strip()
        text = self.input_text.get("1.0", tk.END).strip()
        
        try:
            if algorithm == "Caesar Cipher":
                result = self.encrypt_caesar(text, key)
            elif algorithm == "Vigenère Cipher":
                result = self.encrypt_vigenere(text, key)
            else:  # Plaintext
                result = text
            
            self.display_output(result)
            self.add_to_history("Encrypt", algorithm, key, text, result)
            self.update_status(f"Enkripsi berhasil menggunakan {algorithm}!", "success")
            
        except Exception as e:
            self.update_status(f"Error: {str(e)}", "error")
    
    def decrypt_text(self):
        """Dekripsi teks berdasarkan algoritma yang dipilih"""
        if not self.validate_input():
            return
        
        algorithm = self.algorithm_var.get()
        key = self.key_var.get().strip()
        text = self.input_text.get("1.0", tk.END).strip()
        
        try:
            if algorithm == "Caesar Cipher":
                result = self.decrypt_caesar(text, key)
            elif algorithm == "Vigenère Cipher":
                result = self.decrypt_vigenere(text, key)
            else:  # Plaintext
                result = text
            
            self.display_output(result)
            self.add_to_history("Decrypt", algorithm, key, text, result)
            self.update_status(f"Dekripsi berhasil menggunakan {algorithm}!", "success")
            
        except Exception as e:
            self.update_status(f"Error: {str(e)}", "error")
    
    def display_output(self, text):
        """Menampilkan hasil di output area"""
        self.output_text.config(state='normal')
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.config(state='disabled')
        
        # Update info
        char_count = len(text)
        word_count = len(text.split())
        self.output_info.config(text=f"Karakter: {char_count} | Kata: {word_count}")
    
    def clear_form(self):
        """Membersihkan form"""
        self.input_text.delete("1.0", tk.END)
        self.key_var.set("")
        self.output_text.config(state='normal')
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state='disabled')
        self.output_info.config(text="Hasil akan muncul di sini...")
        self.update_status("Form telah dibersihkan", "info")
    
    def copy_to_clipboard(self):
        """Copy output ke clipboard"""
        output = self.output_text.get("1.0", tk.END).strip()
        if output:
            try:
                pyperclip.copy(output)
                self.update_status("Teks berhasil disalin ke clipboard!", "success")
            except:
                # Fallback jika pyperclip tidak tersedia
                self.root.clipboard_clear()
                self.root.clipboard_append(output)
                self.update_status("Teks berhasil disalin ke clipboard!", "success")
        else:
            self.update_status("Tidak ada teks untuk disalin", "warning")
    
    def add_to_history(self, operation, algorithm, key, input_text, output_text):
        """Menambahkan ke history"""
        history_entry = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'operation': operation,
            'algorithm': algorithm,
            'key': key,
            'input': input_text[:50] + "..." if len(input_text) > 50 else input_text,
            'output': output_text[:50] + "..." if len(output_text) > 50 else output_text
        }
        self.history.append(history_entry)
        
        # Batasi history maksimal 50 entri
        if len(self.history) > 50:
            self.history.pop(0)
    
    def show_history(self):
        """Menampilkan history dalam window terpisah"""
        if not self.history:
            messagebox.showinfo("History", "Belum ada history enkripsi/dekripsi")
            return
        
        history_window = tk.Toplevel(self.root)
        history_window.title("📜 History Enkripsi/Dekripsi")
        history_window.geometry("800x500")
        history_window.configure(bg=self.colors['bg'])
        
        # Header
        header_label = tk.Label(
            history_window,
            text="📜 History Enkripsi/Dekripsi",
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        header_label.pack(pady=20)
        
        # History listbox dengan scrollbar
        frame = tk.Frame(history_window, bg=self.colors['bg'])
        frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side='right', fill='y')
        
        history_listbox = tk.Listbox(
            frame,
            yscrollcommand=scrollbar.set,
            font=('Consolas', 9),
            height=20
        )
        history_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=history_listbox.yview)
        
        # Populate history
        for i, entry in enumerate(reversed(self.history)):
            history_text = (
                f"{entry['timestamp']} | {entry['operation']} | {entry['algorithm']} | "
                f"Key: {entry['key']} | Input: {entry['input']} | Output: {entry['output']}"
            )
            history_listbox.insert(tk.END, history_text)
        
        # Clear history button
        clear_history_btn = tk.Button(
            history_window,
            text="🗑️ Clear History",
            command=lambda: self.clear_history(history_window),
            font=('Segoe UI', 10),
            bg=self.colors['danger'],
            fg='white',
            relief='flat',
            padx=20,
            pady=5
        )
        clear_history_btn.pack(pady=(0, 20))
    
    def clear_history(self, window):
        """Membersihkan history"""
        if messagebox.askyesno("Konfirmasi", "Hapus semua history?"):
            self.history.clear()
            window.destroy()
            self.update_status("History telah dihapus", "info")
    
    def toggle_dark_mode(self):
        """Toggle dark mode"""
        self.dark_mode = self.dark_mode_var.get()
        
        if self.dark_mode:
            # Dark theme colors
            self.colors.update({
                'bg': '#2c3e50',
                'card': '#34495e',
                'text': '#ecf0f1',
                'text_light': '#bdc3c7'
            })
        else:
            # Light theme colors
            self.colors.update({
                'bg': '#f0f2f5',
                'card': '#ffffff',
                'text': '#333333',
                'text_light': '#6c757d'
            })
        
        # Update UI colors
        self.update_theme()
        self.update_status(f"{'Dark' if self.dark_mode else 'Light'} mode activated", "info")
    
    def update_theme(self):
        """Update tema warna UI"""
        # Implementasi sederhana - dalam aplikasi nyata, ini akan lebih kompleks
        self.root.configure(bg=self.colors['bg'])
        self.update_status("Theme updated", "info")
    
    def update_status(self, message, status_type="info"):
        """Update status bar"""
        colors = {
            'success': '#28a745',
            'error': '#dc3545',
            'warning': '#ffc107',
            'info': '#17a2b8'
        }
        
        self.status_var.set(message)
        self.status_label.config(fg=colors.get(status_type, '#333333'))
        
        # Auto clear status after 5 seconds
        self.root.after(5000, lambda: self.status_var.set("Ready"))
    
    def update_time(self):
        """Update waktu di status bar"""
        self.time_label.config(text=datetime.now().strftime("%H:%M:%S"))
        self.root.after(1000, self.update_time)

def main():
    """Main function"""
    root = tk.Tk()
    app = CipherTool(root)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() - root.winfo_width()) // 2
    y = (root.winfo_screenheight() - root.winfo_height()) // 2
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()