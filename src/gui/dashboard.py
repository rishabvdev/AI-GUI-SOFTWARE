import customtkinter as ctk
from gui.chatbot_window import ChatbotWindow

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Dashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI GUI Software")
        self.geometry("1400x800")

        self.sidebar()
        self.main_content()

    def sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=250,
            corner_radius=0
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        logo = ctk.CTkLabel(
            sidebar,
            text="AI GUI",
            font=("Arial", 32, "bold")
        )

        logo.pack(
            pady=(40, 30)
        )

        buttons = [
            ("Dashboard", None),
            ("AI Chat", self.open_chatbot),
            ("Automation", None),
            ("Analytics", None),
            ("Settings", None)
        ]

        for text, command in buttons:

            btn = ctk.CTkButton(
                sidebar,
                text=text,
                height=45,
                corner_radius=12,
                command=command
            )

            btn.pack(
                fill="x",
                padx=20,
                pady=10
            )

    def main_content(self):

        container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        # HEADER

        title = ctk.CTkLabel(
            container,
            text="Welcome, RISHAB VISHWAKARMA",
            font=("Arial", 36, "bold")
        )

        title.pack(
            anchor="w",
            pady=(10, 10)
        )

        subtitle = ctk.CTkLabel(
            container,
            text="AI-powered workflow automation desktop software",
            font=("Arial", 18)
        )

        subtitle.pack(anchor="w")

        # STATS SECTION

        stats_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            pady=30
        )

        self.create_stat_card(
            stats_frame,
            "Total Chats",
            "128",
            0
        )

        self.create_stat_card(
            stats_frame,
            "AI Tasks",
            "42",
            1
        )

        self.create_stat_card(
            stats_frame,
            "Automations",
            "16",
            2
        )

        # FEATURE CARDS

        cards_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        cards_frame.pack(
            fill="x",
            pady=20
        )

        self.create_card(
            cards_frame,
            "AI Chatbot",
            "Talk with AI models instantly",
            0
        )

        self.create_card(
            cards_frame,
            "Automation",
            "Automate workflows with AI",
            1
        )

        self.create_card(
            cards_frame,
            "Analytics",
            "Monitor AI performance",
            2
        )

    def create_stat_card(self, parent, title, value, column):

        card = ctk.CTkFrame(
            parent,
            width=240,
            height=120,
            corner_radius=20
        )

        card.grid(
            row=0,
            column=column,
            padx=20
        )

        card.grid_propagate(False)

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 34, "bold"),
            text_color="#4da6ff"
        )

        value_label.pack(
            pady=(20, 5)
        )

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 16)
        )

        title_label.pack()

    def create_card(self, parent, title, desc, column):

        card = ctk.CTkFrame(
            parent,
            width=300,
            height=180,
            corner_radius=20
        )

        card.grid(
            row=0,
            column=column,
            padx=20
        )

        card.grid_propagate(False)

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 24, "bold")
        )

        title_label.pack(
            pady=(30, 10)
        )

        desc_label = ctk.CTkLabel(
            card,
            text=desc,
            font=("Arial", 15)
        )

        desc_label.pack()

    def open_chatbot(self):

        chatbot = ChatbotWindow(self)
        chatbot.grab_set()