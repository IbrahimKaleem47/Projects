import tkinter as tk
from tkinter import font as tkfont
import random
import time

# ─── COLOUR PALETTE ───────────────────────────────────────────────
BG        = "#0d0d0d"
PANEL     = "#141414"
CARD      = "#1a1a1a"
BORDER    = "#2a2a2a"
ACCENT    = "#c8a84b"   # gold / UET colour
RED       = "#e05252"
GREEN     = "#52e07a"
BLUE      = "#5286e0"
PURPLE    = "#9b52e0"
TEXT      = "#e8e0d0"
SUBTEXT   = "#7a7060" 
WHITE     = "#ffffff"

# ─── GAME DATA ────────────────────────────────────────────────────
RANDOM_EVENTS = [
    ("💡 Load shedding right before submission!", "gpa", -5, "health", 0),
    ("🐛 Found a cockroach in your meal. Classic mess.", "health", -8, "social", -3),
    ("🕌 Azan woke you up. Actually attended Fajr prayers!", "health", +5, "gpa", +3),
    ("📡 WiFi went down for 6 hours.", "gpa", -7, "social", +5),
    ("🌧️ It rained and the hostel roof leaked... again.", "health", -5, "gpa", -3),
    ("🏏 Spontaneous cricket match in the ground!", "health", +8, "social", +10),
    ("👮 Warden doing room inspection. Panic mode.", "social", -5, "health", -5),
    ("🍕 Someone ordered pizza and shared with floor.", "health", +8, "social", +12),
    ("📚 Friend explained the whole syllabus at 2 AM.", "gpa", +10, "social", +5),
    ("🦟 Dengue spray day. Everyone evacuated.", "health", +5, "social", +8),
    ("🎮 All-nighter gaming session. Big mistake.", "gpa", -8, "health", -10),
    ("📞 Mom called and asked if you're eating properly.", "health", 0, "social", +5),
    ("🔧 Hot water geyser broke. Cold shower season.", "health", -7, "gpa", 0),
    ("🏊 UET pool was actually open today!", "health", +12, "social", +8),
    ("📄 Surprise quiz you didn't study for.", "gpa", -12, "health", -5),
    ("☕ Chai wala bhai gave you extra chai for free.", "health", +5, "social", +5),
    ("🛏️ Roommate's alarm didn't wake him. It woke YOU.", "health", -5, "gpa", -3),
    ("🏟️ Went to Junaid Jamshed Stadium, UET won!", "social", +15, "health", +5),
    ("💊 Caught a cold from shared bathroom.", "health", -12, "gpa", -5),
    ("🎉 Seniors threw a party on the rooftop.", "social", +15, "health", -5),
]

MORNING_CHOICES = [
    {
        "text": "🌅 Wake up for 8 AM class (bravely)",
        "gpa": +8, "health": -3, "social": 0,
        "msg": "You made it! Half the class didn't. Respect."
    },
    {
        "text": "😴 Sleep till 11 AM (miss the lecture)",
        "gpa": -10, "health": +8, "social": 0,
        "msg": "Sweet dreams. The syllabus won't study itself though."
    },
    {
        "text": "📱 Lie in bed scrolling reels till late",
        "gpa": -5, "health": -5, "social": +3,
        "msg": "3 hours passed. You learned nothing but know every meme."
    },
]

FOOD_CHOICES = [
    {
        "text": "🍛 Eat in university mess (brave soul)",
        "gpa": 0, "health": -5, "social": +5,
        "msg": "The daal was... educational. Something moved in it."
    },
    {
        "text": "🌯 Shawarma from outside the gate",
        "gpa": 0, "health": +5, "social": +5,
        "msg": "Absolutely delicious. Your wallet cried a little."
    },
    {
        "text": "🍜 Cup noodles in the room (broke student mode)",
        "gpa": +3, "health": -8, "social": -5,
        "msg": "Saved money. Gained regret. Classic engineering diet."
    },
    {
        "text": "🍽️ Skip meal entirely (assignment mode)",
        "gpa": +5, "health": -12, "social": -5,
        "msg": "Finished 2 more MCQs. Hunger is temporary, CGPA is forever."
    },
]

AFTERNOON_CHOICES = [
    {
        "text": "📖 Study in the library (heroic choice)",
        "gpa": +12, "health": -3, "social": -5,
        "msg": "You studied. Your future self will thank you. Probably."
    },
    {
        "text": "🏏 Cricket at Junaid Jamshed Stadium",
        "gpa": -5, "health": +15, "social": +12,
        "msg": "UET's stadium delivered! You're the star player today."
    },
    {
        "text": "🏊 Swim at UET pool",
        "gpa": -3, "health": +18, "social": +8,
        "msg": "The pool was actually clean today. Historic event."
    },
    {
        "text": "🛋️ Take a nap (strategic rest)",
        "gpa": -2, "health": +10, "social": 0,
        "msg": "2-hour nap turned into 5. Nature is healing."
    },
    {
        "text": "🎮 Play PUBG with floor mates",
        "gpa": -8, "health": -3, "social": +15,
        "msg": "Chicken dinner! Academic dinner? Not so much."
    },
]

NIGHT_CHOICES = [
    {
        "text": "🌙 Sleep by 11 PM (mythical achievement)",
        "gpa": +5, "health": +12, "social": -5,
        "msg": "8 hours of sleep. You're practically a different species."
    },
    {
        "text": "📚 Study till 2 AM (chai-powered)",
        "gpa": +15, "health": -10, "social": 0,
        "msg": "6 cups of chai deep. You understand eigenvalues now."
    },
    {
        "text": "🌃 Late night adda on the rooftop",
        "gpa": -5, "health": -5, "social": +18,
        "msg": "Philosophy at 3 AM hits different. No regrets."
    },
    {
        "text": "📺 Watch cricket match (Pakistan is playing!)",
        "gpa": -8, "health": -5, "social": +10,
        "msg": "Pakistan won! Sleep is for people without pride."
    },
]

ENDINGS = [
    {
        "min_gpa": 75, "min_health": 60, "min_social": 60,
        "title": "🏆 DEAN'S LIST LEGEND",
        "color": ACCENT,
        "desc": "Bhai, you actually did it! Top GPA, healthy body, great social life. UET is proud. Your parents are shocked. You might actually get that MS abroad."
    },
    {
        "min_gpa": 65, "min_health": 40, "min_social": 40,
        "title": "✅ SOLID SEMESTER",
        "color": GREEN,
        "desc": "Decent GPA, you survived the mess food, and made some friends. UET life is hard but you held your ground. Keep this up!"
    },
    {
        "min_gpa": 50, "min_health": 30, "min_social": 0,
        "title": "😅 JUST PASSED",
        "color": BLUE,
        "desc": "You passed. Barely. The supplementary exam was close. The mess food did some damage. Next semester, maybe try the library once?"
    },
    {
        "min_gpa": 0, "min_health": 0, "min_social": 0,
        "title": "💀 BHAI GHAR CHALE JAO",
        "color": RED,
        "desc": "GPA tanked, health destroyed by mess food, and you haven't seen sunlight in weeks. The warden has sent a letter home. Amma is calling."
    },
]


class UETSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("UET Hostel Life Simulator 🏛️")
        self.root.geometry("820x680")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        # Stats
        self.gpa    = 60
        self.health = 70
        self.social = 50
        self.day    = 1
        self.total_days = 14  # 2-week semester sprint
        self.phase  = "morning"  # morning → food → afternoon → night → event → next day

        # Fonts
        self.f_title  = tkfont.Font(family="Consolas", size=18, weight="bold")
        self.f_sub    = tkfont.Font(family="Consolas", size=11)
        self.f_small  = tkfont.Font(family="Consolas", size=9)
        self.f_btn    = tkfont.Font(family="Consolas", size=10, weight="bold")
        self.f_stat   = tkfont.Font(family="Consolas", size=10, weight="bold")
        self.f_big    = tkfont.Font(family="Consolas", size=28, weight="bold")
        self.f_med    = tkfont.Font(family="Consolas", size=13, weight="bold")

        self.build_ui()
        self.show_splash()

    # ── UI SKELETON ──────────────────────────────────────────────
    def build_ui(self):
        # Header
        hdr = tk.Frame(self.root, bg=PANEL, height=60)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="⚡ UET HOSTEL LIFE SIMULATOR", font=self.f_title,
                 bg=PANEL, fg=ACCENT).pack(side="left", padx=20, pady=12)
        self.day_label = tk.Label(hdr, text="", font=self.f_sub, bg=PANEL, fg=SUBTEXT)
        self.day_label.pack(side="right", padx=20)

        # Stat bar
        stat_bar = tk.Frame(self.root, bg=BORDER, height=2)
        stat_bar.pack(fill="x")
        self.stat_frame = tk.Frame(self.root, bg=PANEL, height=70)
        self.stat_frame.pack(fill="x")
        self.stat_frame.pack_propagate(False)
        self._build_stats()

        # Divider
        tk.Frame(self.root, bg=BORDER, height=2).pack(fill="x")

        # Main area
        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(fill="both", expand=True, padx=30, pady=20)

    def _build_stats(self):
        for w in self.stat_frame.winfo_children():
            w.destroy()
        stats = [
            ("📚 GPA",      self.gpa,    ACCENT),
            ("💪 Health",   self.health, GREEN),
            ("🎉 Social",   self.social, PURPLE),
        ]
        for label, val, color in stats:
            col = tk.Frame(self.stat_frame, bg=PANEL)
            col.pack(side="left", expand=True, fill="both", padx=15, pady=8)
            tk.Label(col, text=label, font=self.f_small, bg=PANEL, fg=SUBTEXT).pack(anchor="w")
            bar_bg = tk.Frame(col, bg=BORDER, height=8)
            bar_bg.pack(fill="x", pady=2)
            bar_bg.pack_propagate(False)
            pct = max(0, min(100, val))
            bar_fill = tk.Frame(bar_bg, bg=color, height=8, width=int(pct * 1.5))
            bar_fill.place(x=0, y=0, relheight=1, relwidth=pct/100)
            tk.Label(col, text=f"{val}/100", font=self.f_stat, bg=PANEL, fg=color).pack(anchor="w")

    def clear_main(self):
        for w in self.main.winfo_children():
            w.destroy()

    # ── SPLASH SCREEN ────────────────────────────────────────────
    def show_splash(self):
        self.clear_main()
        self.day_label.config(text="")
        tk.Label(self.main, text="🏛️", font=tkfont.Font(size=48),
                 bg=BG, fg=ACCENT).pack(pady=(20, 5))
        tk.Label(self.main, text="Welcome to UET Lahore", font=self.f_big,
                 bg=BG, fg=WHITE).pack()
        tk.Label(self.main, text="Boys Hostel Edition", font=self.f_med,
                 bg=BG, fg=ACCENT).pack(pady=(0, 10))
        desc = (
            "You are a fresh UET engineering student.\n"
            "Survive 14 days of hostel life — dodge the mess food,\n"
            "survive load shedding, hit Junaid Jamshed Stadium,\n"
            "maybe even take a dip in the UET pool.\n\n"
            "Keep your GPA, Health & Social Life in balance.\n"
            "Your ending depends on all three. Good luck, bhai! 🤙"
        )
        tk.Label(self.main, text=desc, font=self.f_sub,
                 bg=BG, fg=TEXT, justify="center").pack(pady=10)
        self._btn("🚀  START SEMESTER", self.next_phase, ACCENT, BG).pack(pady=15)

    # ── PHASE CONTROLLER ─────────────────────────────────────────
    def next_phase(self):
        if self.day > self.total_days:
            self.show_ending()
            return

        if self.phase == "morning":
            self.show_choices("🌅 MORNING — Day " + str(self.day),
                              "What do you do when the alarm rings?",
                              MORNING_CHOICES, "food")
        elif self.phase == "food":
            self.show_choices("🍽️ FOOD TIME",
                              "The mess doors are open (use at your own risk):",
                              FOOD_CHOICES, "afternoon")
        elif self.phase == "afternoon":
            self.show_choices("☀️ AFTERNOON FREE TIME",
                              "How do you spend the afternoon?",
                              AFTERNOON_CHOICES, "night")
        elif self.phase == "night":
            self.show_choices("🌙 NIGHT TIME",
                              "The hostel quiets down (mostly):",
                              NIGHT_CHOICES, "event")
        elif self.phase == "event":
            self.random_event()

    def show_choices(self, title, subtitle, choices, next_phase):
        self.clear_main()
        self.day_label.config(text=f"Day {self.day}/{self.total_days}  •  Phase: {self.phase.upper()}")
        tk.Label(self.main, text=title, font=self.f_med, bg=BG, fg=ACCENT).pack(anchor="w")
        tk.Label(self.main, text=subtitle, font=self.f_sub, bg=BG, fg=SUBTEXT).pack(anchor="w", pady=(2, 12))

        for ch in choices:
            self._choice_card(ch, next_phase)

    def _choice_card(self, ch, next_phase):
        card = tk.Frame(self.main, bg=CARD, relief="flat", bd=0,
                        highlightbackground=BORDER, highlightthickness=1,
                        cursor="hand2")
        card.pack(fill="x", pady=5)

        inner = tk.Frame(card, bg=CARD)
        inner.pack(fill="x", padx=15, pady=10)
        tk.Label(inner, text=ch["text"], font=self.f_btn, bg=CARD, fg=TEXT,
                 anchor="w").pack(fill="x")

        # Stat preview
        row = tk.Frame(inner, bg=CARD)
        row.pack(anchor="w", pady=(3, 0))
        self._stat_pill(row, "📚", ch["gpa"])
        self._stat_pill(row, "💪", ch["health"])
        self._stat_pill(row, "🎉", ch["social"])

        def on_click(event=None, c=ch, np=next_phase):
            self.apply_choice(c, np)

        for widget in [card, inner] + inner.winfo_children() + row.winfo_children():
            widget.bind("<Button-1>", on_click)
            widget.bind("<Enter>", lambda e, w=card: w.config(bg="#222222",
                         highlightbackground=ACCENT))
            widget.bind("<Leave>", lambda e, w=card: w.config(bg=CARD,
                         highlightbackground=BORDER))

    def _stat_pill(self, parent, icon, val):
        color = GREEN if val >= 0 else RED
        sign  = "+" if val >= 0 else ""
        tk.Label(parent, text=f"{icon}{sign}{val}", font=self.f_small,
                 bg=CARD, fg=color).pack(side="left", padx=(0, 10))

    def apply_choice(self, ch, next_phase):
        self.gpa    = max(0, min(100, self.gpa    + ch["gpa"]))
        self.health = max(0, min(100, self.health + ch["health"]))
        self.social = max(0, min(100, self.social + ch["social"]))
        self._build_stats()
        self.phase = next_phase
        self.show_feedback(ch["msg"], self.next_phase)

    def show_feedback(self, msg, callback):
        self.clear_main()
        tk.Label(self.main, text="", bg=BG).pack(pady=30)
        tk.Label(self.main, text=msg, font=self.f_med, bg=BG,
                 fg=TEXT, wraplength=600, justify="center").pack(pady=10)
        tk.Label(self.main, text="", bg=BG).pack(pady=10)
        self._btn("Continue →", callback, ACCENT, BG).pack()

    # ── RANDOM EVENT ─────────────────────────────────────────────
    def random_event(self):
        ev = random.choice(RANDOM_EVENTS)
        name, stat1, val1, stat2, val2 = ev

        def apply_and_advance():
            for stat, val in [(stat1, val1), (stat2, val2)]:
                if stat == "gpa":
                    self.gpa    = max(0, min(100, self.gpa    + val))
                elif stat == "health":
                    self.health = max(0, min(100, self.health + val))
                elif stat == "social":
                    self.social = max(0, min(100, self.social + val))
            self._build_stats()
            self.day   += 1
            self.phase  = "morning"
            self.next_phase()

        self.clear_main()
        self.day_label.config(text=f"Day {self.day}/{self.total_days}  •  RANDOM EVENT!")
        tk.Label(self.main, text="⚡ RANDOM EVENT!", font=self.f_med,
                 bg=BG, fg=RED).pack(pady=(20, 5))
        tk.Label(self.main, text=name, font=self.f_med, bg=BG,
                 fg=WHITE, wraplength=600, justify="center").pack(pady=10)

        # Show stat changes
        row = tk.Frame(self.main, bg=BG)
        row.pack(pady=10)
        for stat, val in [(stat1, val1), (stat2, val2)]:
            if val != 0:
                icon  = {"gpa": "📚", "health": "💪", "social": "🎉"}[stat]
                color = GREEN if val > 0 else RED
                sign  = "+" if val > 0 else ""
                tk.Label(row, text=f"{icon} {sign}{val}",
                         font=tkfont.Font(family="Consolas", size=16, weight="bold"),
                         bg=BG, fg=color).pack(side="left", padx=15)

        tk.Label(self.main, text="", bg=BG).pack(pady=10)
        self._btn("Next Day →", apply_and_advance, ACCENT, BG).pack()

    # ── ENDING ───────────────────────────────────────────────────
    def show_ending(self):
        self.clear_main()
        self.day_label.config(text="SEMESTER COMPLETE!")

        ending = ENDINGS[-1]
        for e in ENDINGS:
            if self.gpa >= e["min_gpa"] and self.health >= e["min_health"] and self.social >= e["min_social"]:
                ending = e
                break

        tk.Label(self.main, text="🎓 SEMESTER OVER!", font=self.f_med,
                 bg=BG, fg=SUBTEXT).pack(pady=(10, 5))
        tk.Label(self.main, text=ending["title"], font=self.f_big,
                 bg=BG, fg=ending["color"]).pack(pady=5)
        tk.Label(self.main, text=ending["desc"], font=self.f_sub,
                 bg=BG, fg=TEXT, wraplength=600, justify="center").pack(pady=15)

        # Final scores
        score_frame = tk.Frame(self.main, bg=CARD,
                               highlightbackground=BORDER, highlightthickness=1)
        score_frame.pack(pady=10, padx=60, fill="x")
        tk.Label(score_frame, text="FINAL STATS", font=self.f_stat,
                 bg=CARD, fg=SUBTEXT).pack(pady=(10, 5))
        for label, val, color in [("📚 GPA Score", self.gpa, ACCENT),
                                   ("💪 Health",    self.health, GREEN),
                                   ("🎉 Social",    self.social, PURPLE)]:
            row = tk.Frame(score_frame, bg=CARD)
            row.pack(fill="x", padx=20, pady=3)
            tk.Label(row, text=label, font=self.f_sub, bg=CARD, fg=TEXT).pack(side="left")
            tk.Label(row, text=str(val), font=self.f_stat, bg=CARD, fg=color).pack(side="right")
        tk.Label(score_frame, text="", bg=CARD).pack(pady=5)

        self._btn("🔄  Play Again", self.restart, ACCENT, BG).pack(pady=15)

    def restart(self):
        self.gpa    = 60
        self.health = 70
        self.social = 50
        self.day    = 1
        self.phase  = "morning"
        self._build_stats()
        self.show_splash()

    # ── HELPER ───────────────────────────────────────────────────
    def _btn(self, text, cmd, bg, fg):
        return tk.Button(self.main, text=text, font=self.f_btn,
                         bg=bg, fg=fg, activebackground=SUBTEXT,
                         activeforeground=WHITE, relief="flat",
                         padx=25, pady=10, cursor="hand2",
                         command=cmd)


# ─── MAIN ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = UETSimulator(root)
    root.mainloop()
