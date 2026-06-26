import customtkinter as ctk
from CTkTable import CTkTable

import database

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Lucifer Market Assistant")
        self.geometry("1200x700")

        # Sol Menü
        self.left = ctk.CTkFrame(self, width=230)
        self.left.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkLabel(
            self.left,
            text="⭐ Favoriler",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        self.favoriteList = ctk.CTkTextbox(
            self.left,
            width=190,
            height=560
        )

        self.favoriteList.pack()

        # Sağ Panel
        self.right = ctk.CTkFrame(self)
        self.right.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        ctk.CTkLabel(
            self.right,
            text="Lucifer Market Assistant",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        self.entry = ctk.CTkEntry(
            self.right,
            width=400,
            placeholder_text="Item adı..."
        )

        self.entry.pack(pady=10)

        self.button = ctk.CTkButton(
            self.right,
            text="🔍 Ara",
            command=self.search
        )

        self.button.pack(pady=10)

        self.table = CTkTable(
            master=self.right,
            row=2,
            column=4,
            values=[
                ["Item", "Son Fiyat", "Ortalama", "Durum"],
                ["-", "-", "-", "-"]
            ]
        )

        self.table.pack(pady=20)

        self.status = ctk.CTkLabel(
            self.right,
            text="Hazır"
        )

        self.status.pack()

        self.refreshFavorites()