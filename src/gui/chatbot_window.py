import customtkinter as ctk
import threading
import time

from api.openai_client import ask_ai
from database.db_manager import DatabaseManager


class ChatbotWindow(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.db = DatabaseManager()

        self.title("AI Assistant")
        self.geometry("1100x700")

        self.configure(fg_color="#1a1a1a")

        self.build_ui()
        self.load_chat_history()

    def build_ui(self):

        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True)

        # LEFT SIDEBAR

        self.history_frame = ctk.CTkFrame(
            main_frame,
            width=250
        )

        self.history_frame.pack(
            side="left",
            fill="y",
            padx=10,
            pady=10
        )

        history_title = ctk.CTkLabel(
            self.history_frame,
            text="Chat History",
            font=("Arial", 22, "bold")
        )

        history_title.pack(pady=20)

        self.history_box = ctk.CTkTextbox(
            self.history_frame,
            width=220,
            height=600
        )

        self.history_box.pack(
            padx=10,
            pady=10
        )

        # RIGHT CHAT AREA

        chat_frame = ctk.CTkFrame(main_frame)

        chat_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        top_bar = ctk.CTkFrame(
            chat_frame,
            fg_color="transparent"
        )

        top_bar.pack(
            fill="x",
            padx=20,
            pady=10
        )

        title = ctk.CTkLabel(
            top_bar,
            text="AI Assistant",
            font=("Arial", 30, "bold")
        )

        title.pack(side="left")

        # MODEL SELECTOR

        self.model_selector = ctk.CTkOptionMenu(
            top_bar,
            values=[
                "gpt-4o-mini",
                "gpt-4o"
            ]
        )

        self.model_selector.pack(side="right", padx=10)

        # EXPORT BUTTON

        export_btn = ctk.CTkButton(
            top_bar,
            text="Export Chats",
            command=self.export_chats
        )

        export_btn.pack(side="right")

        self.chat_box = ctk.CTkTextbox(
            chat_frame,
            width=760,
            height=450,
            corner_radius=15,
            font=("Arial", 16)
        )

        self.chat_box.pack(pady=10)

        input_frame = ctk.CTkFrame(
            chat_frame,
            fg_color="transparent"
        )

        input_frame.pack(
            fill="x",
            padx=30,
            pady=20
        )

        self.user_input = ctk.CTkEntry(
            input_frame,
            height=50,
            font=("Arial", 15),
            placeholder_text="Ask anything..."
        )

        self.user_input.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        send_btn = ctk.CTkButton(
            input_frame,
            text="Send",
            width=120,
            height=50,
            corner_radius=12,
            command=self.start_ai_thread
        )

        send_btn.pack(side="right")

    def load_chat_history(self):

        chats = self.db.get_chats()

        self.history_box.delete("1.0", "end")

        for chat in chats:

            self.history_box.insert(
                "end",
                f"🧑 {chat[1][:30]}...\n\n"
            )

    def export_chats(self):

        filepath = self.db.export_chats()

        self.chat_box.insert(
            "end",
            f"\n✅ Chats exported to:\n{filepath}\n\n"
        )

    def start_ai_thread(self):

        threading.Thread(
            target=self.send_message,
            daemon=True
        ).start()

    def send_message(self):

        prompt = self.user_input.get()

        if not prompt.strip():
            return

        selected_model = self.model_selector.get()

        self.chat_box.insert(
            "end",
            f"\n🧑 You:\n{prompt}\n\n"
        )

        self.chat_box.insert(
            "end",
            f"🤖 {selected_model} is typing"
        )

        self.chat_box.see("end")

        self.user_input.delete(0, "end")

        try:

            for _ in range(3):

                self.chat_box.insert("end", ".")

                self.chat_box.see("end")

                self.update()

                time.sleep(0.4)

            self.chat_box.insert("end", "\n\n")

            response = ask_ai(
                prompt,
                selected_model
            )

            self.db.save_chat(prompt, response)

            self.load_chat_history()

            self.chat_box.insert(
                "end",
                f"🤖 {selected_model}:\n"
            )

            for char in response:

                self.chat_box.insert("end", char)

                self.chat_box.see("end")

                self.update()

                time.sleep(0.005)

            self.chat_box.insert("end", "\n\n")

        except Exception as e:

            self.chat_box.insert(
                "end",
                f"\n❌ Error:\n{str(e)}\n\n"
            )

        self.chat_box.see("end")