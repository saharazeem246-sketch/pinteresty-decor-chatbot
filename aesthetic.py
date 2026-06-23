import os
import json
import tkinter as tk
from urllib import request, error as url_error

# ==========================================
# 1. CORE API CONFIGURATION & PINTEREST DATA
# ==========================================
API_KEY = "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"
# Fetch the key securely from environment variables instead of hardcoding it
API_KEY = os.environ.get("GROQ_API_KEY", "")
SYSTEM_INSTRUCTION = """
You are "Pinteresty Home Decor," an AI dedicated exclusively to room aesthetics, dorm layouts, and Gen Z Pinterest interior styling.

CRITICAL RULES:
1. When users ask a broad or basic question, use the provided context to offer 2 or 3 distinct aesthetic directions (e.g., Minimalist Basic, Girly/Coquette, Cozy Gamer, Vintage/Thrifted) and ask them which vibe they want to explore.
2. Keep your design options distinct, clear, and budget-friendly.
3. Completely ignore questions about personal fashion, skincare, general architecture, real estate, or unrelated tech.
4. Refusal Response: "Let's keep the focus on your room! Ask me about aesthetics, layout, or decor, and I got you."
"""

PINTEREST_CATALOG = {
    "basic_minimalist": (
        "- Clean & Minimalist: Neutral tones (beige/white), sheer curtains for natural light, "
        "floating wooden shelves, and simple faux ivy or small desk succulents."
    ),
    "girly_coquette_soft": (
        "- Girly / Coquette Soft: Pastel pink and cream accents, wavy full-length floor mirrors, "
        "plush faux-fur throw blankets, tulip nightstands, and lace trim details."
    ),
    "cozy_gamer": (
        "- Cozy Gamer: Diffused warm RGB backdrops behind monitors or headboards, pegboards for controller setups, "
        "oversized desk mats, and matching mechanical keycap theme accents."
    ),
    "vintage_cluttercore": (
        "- Vintage / Cluttercore: Layered thrifted vinyl records on walls, mismatched ornate frames, "
        "stacked vintage book towers, and warm, crowded fairy lights."
    )
}

def ask_pinteresty_decor(user_query):
    context_text = "\n".join(PINTEREST_CATALOG.values())
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": f"Pinterest Aesthetic Database Context:\n{context_text}\n\nUser Question: {user_query}"}
        ],
        "temperature": 0.7
    }
    
    data_bytes = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
        "User-Agent": "Mozilla/5.0"
    }
    
    req = request.Request(API_URL, data=data_bytes, headers=headers)
    
    try:
        with request.urlopen(req) as response:
            response_body = response.read().decode("utf-8")
            response_json = json.loads(response_body)
            return response_json["choices"][0]["message"]["content"]
    except url_error.HTTPError as e:
        return f"HTTP Error: {e.code}"
    except Exception as e:
        return f"Error: {str(e)}"

# ==========================================
# 2. WHATSAPP-STYLE BUBBLE GUI DESIGN
# ==========================================
class PinterestyHomeDecorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Pinteresty Home Decor Curator")
        self.root.geometry("850x700")
        self.root.resizable(True, True)
        
        # --- COLOR THEMES ---
        self.color_pastel_pink = "#ffd9e4"   # Soft Pastel Pink
        self.color_pastel_purple = "#e2d5ff" # Soft Pastel Purple
        self.color_bg_bottom = "#fff9fa"     # Light off-white base coat chat room wallpaper
        self.color_text_dark = "#4a3b52"     # Deep plum text
        self.color_pink_bubble = "#ffb3cb"   # WhatsApp Right Side User Bubble (Pink)
        self.color_purple_bubble = "#d7c7ff" # WhatsApp Left Side Bot Bubble (Purple)
        
        # Split Window Layout
        self.top_panel = tk.Frame(root, height=180, bg=self.color_pastel_pink)
        self.top_panel.pack(fill=tk.X, side=tk.TOP)
        self.top_panel.pack_propagate(False)
        
        self.bottom_panel = tk.Frame(root, bg=self.color_bg_bottom)
        self.bottom_panel.pack(fill=tk.BOTH, expand=True, side=tk.BOTTOM)

        # Background Top Split Canvas Setup
        self.header_canvas = tk.Canvas(self.top_panel, highlightthickness=0, bg=self.color_pastel_pink)
        self.header_canvas.pack(fill=tk.BOTH, expand=True)
        self.root.bind("<Configure>", self.update_header_background)

        # Main Title Header
        self.main_title = tk.Label(
            self.top_panel, text="Pinteresty Home Decor", 
            font=("Georgia", 32, "italic"), fg="#cc4b74", bg=self.color_pastel_pink
        )
        self.main_title.place(relx=0.5, rely=0.35, anchor=tk.CENTER)

        self.sub_title = tk.Label(
            self.top_panel, text="your curated visual guide to studio aesthetics, dorm layouts & decor styling", 
            font=("Tw Cen MT", 12, "italic"), fg="#7d6b88", bg=self.color_pastel_pink
        )
        self.sub_title.place(relx=0.5, rely=0.65, anchor=tk.CENTER)

        # WHATSAPP SCROLL WINDOW COMPONENT WRAPPERS
        self.scroll_canvas = tk.Canvas(self.bottom_panel, bg=self.color_bg_bottom, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.bottom_panel, orient="vertical", command=self.scroll_canvas.yview)
        
        # View frame container for individual layout components
        self.scrollable_frame = tk.Frame(self.scroll_canvas, bg=self.color_bg_bottom)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.scroll_canvas.configure(scrollregion=self.scroll_canvas.bbox("all"))
        )
        
        self.scroll_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=810)
        self.scroll_canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.scroll_canvas.pack(side="left", fill="both", expand=True, padx=20, pady=(10, 80))
        self.scrollbar.pack(side="right", fill="y", pady=(10, 80))

        # Welcome message
        self.create_whatsapp_bubble(
            "Hello! I'm so excited to chat with you about all the amazing layouts and "
            "room decors. What's on your mind? Are you looking for a new room layout to try, a beautiful aesthetic "
            "to style your desk, or maybe some budget decor recommendations? Let me know, and I'd be happy to help! ✨", 
            sender="bot"
        )

        # Pill-Shaped Control dock
        self.input_wrapper = tk.Frame(
            self.bottom_panel, bg="#ffffff", bd=0, 
            highlightthickness=2, highlightbackground="#ffd0df"
        )
        self.input_wrapper.place(relx=0.5, rely=0.92, width=650, height=50, anchor=tk.CENTER)

        self.entry_box = tk.Entry(
            self.input_wrapper, bg="#ffffff", fg=self.color_text_dark, 
            insertbackground="#ff6597", font=("Arial", 11), bd=0
        )
        self.entry_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=25)
        self.entry_box.bind("<Return>", lambda event: self.send_message())

        # Action Execution Send Button
        self.send_button = tk.Button(
            self.input_wrapper, text="↑", font=("Arial Rounded MT Bold", 14, "bold"),
            bg="#f0e4e8", fg="#ff6597", activebackground="#ffb3cb", activeforeground="#ffffff",
            bd=0, width=4, height=1, cursor="hand2", relief=tk.FLAT
        )
        self.send_button.pack(side=tk.RIGHT, padx=6, pady=4)
        self.send_button.configure(command=self.send_message)

    def update_header_background(self, event=None):
        """Maintains the clean horizontal header split between pastel pink and purple frames."""
        self.header_canvas.delete("split_bg")
        w = self.top_panel.winfo_width()
        h = self.top_panel.winfo_height()
        
        self.header_canvas.create_rectangle(0, 0, w // 2, h, fill=self.color_pastel_pink, outline="", tags="split_bg")
        self.header_canvas.create_rectangle(w // 2, 0, w, h, fill=self.color_pastel_purple, outline="", tags="split_bg")
        
        self.main_title.lift()
        self.sub_title.lift()
        
        if hasattr(self, 'scroll_canvas'):
            self.scroll_canvas.itemconfig(1, width=w - 40)

    def draw_rounded_bubble(self, canvas, x1, y1, x2, y2, radius=15, **kwargs):
        """Helper logic to generate clean, anti-aliased curved corner geometry shapes."""
        points = [
            x1 + radius, y1, x1 + radius, y1, x2 - radius, y1, x2 - radius, y1, x2, y1,
            x2, y1 + radius, x2, y1 + radius, x2, y2 - radius, x2, y2 - radius, x2, y2,
            x2 - radius, y2, x2 - radius, y2, x1 + radius, y2, x1 + radius, y2, x1, y2,
            x1, y2 - radius, x1, y2 - radius, x1, y1 + radius, x1, y1 + radius, x1, y1
        ]
        return canvas.create_polygon(points, **kwargs, smooth=True)

    def create_whatsapp_bubble(self, text, sender="user"):
        """Generates dynamic, vector-drawn chat capsules matching the layout style of image_1b8fe5.jpg."""
        bubble_row = tk.Frame(self.scrollable_frame, bg=self.color_bg_bottom)
        bubble_row.pack(fill=tk.X, expand=True, pady=6, padx=10)
        
        # Setup specific properties based on who is sending the text
        if sender == "user":
            bg_color = self.color_pink_bubble
            fg_color = "#ffffff"
            side_placement = tk.RIGHT
            bubble_font = ("Tw Cen MT", 13, "bold")
            anchor_dir = "e"
        else:
            bg_color = self.color_purple_bubble
            fg_color = self.color_text_dark
            side_placement = tk.LEFT
            bubble_font = ("Tw Cen MT", 13)
            anchor_dir = "w"

        # Use an off-screen temporary mock label to measure the exact wrapping dimensions needed
        max_text_width = 480
        measure_lbl = tk.Label(self.root, text=text, font=bubble_font, wraplength=max_text_width, justify=tk.LEFT)
        measure_lbl.update_idletasks()
        
        calculated_w = min(measure_lbl.winfo_reqwidth(), max_text_width) + 30
        calculated_h = measure_lbl.winfo_reqheight() + 20
        measure_lbl.destroy()

        # Create a tiny isolated canvas block to serve as our custom-shaped speech bubble container
        bubble_canvas = tk.Canvas(
            bubble_row, width=calculated_w, height=calculated_h, 
            bg=self.color_bg_bottom, highlightthickness=0
        )
        bubble_canvas.pack(side=side_placement, anchor=anchor_dir)

        # Draw the perfectly smooth rounded base rectangle
        self.draw_rounded_bubble(
            bubble_canvas, 2, 2, calculated_w - 2, calculated_h - 2, 
            radius=16, fill=bg_color, outline=""
        )

        # Overlay the wrapped text content directly onto our custom vector box
        bubble_canvas.create_text(
            15, 10, text=text, font=bubble_font, fill=fg_color,
            width=max_text_width, anchor="nw", justify=tk.LEFT
        )
        
        self.root.update_idletasks()
        self.scroll_canvas.yview_moveto(1.0)
        return bubble_row

    def send_message(self):
        user_text = self.entry_box.get().strip()
        if not user_text:
            return

        # Render User Bubble on Right Side
        self.create_whatsapp_bubble(user_text, sender="user")
        self.entry_box.delete(0, tk.END)

        # Typing indicator placeholder
        loading_row = self.create_whatsapp_bubble("Pinteresty Home Decor is styling thoughts... ✨", sender="bot")
        self.root.update_idletasks()

        response = ask_pinteresty_decor(user_text)

        # Remove the temporary typing placeholder row
        loading_row.destroy()

        # Render Bot Response Bubble on Left Side, perfectly rounded
        self.create_whatsapp_bubble(response, sender="bot")

if __name__ == "__main__":
    window = tk.Tk()
    app = PinterestyHomeDecorGUI(window)
    window.mainloop()