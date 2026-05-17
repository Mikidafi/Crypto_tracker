import customtkinter as ctk

# Nastavenie vzhľadu
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ConfigApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("User Configuration Manager")
        self.geometry("500x450")
        
        # Naša "databáza" v pamäti
        self.settings = {}

        # --- UI PRVKY ---
        self.label = ctk.CTkLabel(self, text="User Settings Manager", font=("Arial", 20, "bold"))
        self.label.pack(pady=20)

        # Vstupy pre Kľúč a Hodnotu
        self.key_entry = ctk.CTkEntry(self, placeholder_text="Názov (napr. theme)", width=300)
        self.key_entry.pack(pady=10)

        self.val_entry = ctk.CTkEntry(self, placeholder_text="Hodnota (napr. dark)", width=300)
        self.val_entry.pack(pady=10)

        # Tlačidlá
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=20)

        self.add_btn = ctk.CTkButton(self.btn_frame, text="Pridať", command=self.gui_add, width=100)
        self.add_btn.grid(row=0, column=0, padx=5)

        self.view_btn = ctk.CTkButton(self.btn_frame, text="Zobraziť", command=self.gui_view, width=100)
        self.view_btn.grid(row=0, column=1, padx=5)

        self.del_btn = ctk.CTkButton(self.btn_frame, text="Zmazať", command=self.gui_delete, fg_color="red", hover_color="#990000", width=100)
        self.del_btn.grid(row=0, column=2, padx=5)

        # Výstupná textová plocha
        self.output_text = ctk.CTkTextbox(self, width=400, height=150)
        self.output_text.pack(pady=10)

    # --- LOGIKA PREPOJENÁ S TVOJIMI FUNKCIAMI ---

    def gui_add(self):
        k = self.key_entry.get()
        v = self.val_entry.get()
        # Voláme tvoju pôvodnú funkciu (predpokladáme, že je v tom istom súbore)
        res = add_setting(self.settings, (k, v))
        self.update_display(res)

    def gui_view(self):
        res = view_settings(self.settings)
        self.update_display(res)

    def gui_delete(self):
        k = self.key_entry.get()
        res = delete_setting(self.settings, k)
        self.update_display(res)

    def update_display(self, message):
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", message)

if __name__ == "__main__":
    # Uisti sa, že tvoje funkcie (add_setting, atď.) sú definované nad týmto kódom
    app = ConfigApp()
    app.mainloop()
