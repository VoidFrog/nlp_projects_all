"""
Project 2: English SVO Sentence Generator - GUI Application
============================================================
Interactive Tkinter GUI for learning English grammar by building
Subject-Verb-Object sentences step by step.

Features:
- Step-by-step sentence construction wizard
- Visual selection of grammatical properties
- Real-time sentence preview
- Support for all major tenses and sentence types
"""

import tkinter as tk
from tkinter import ttk, messagebox
from grammar_engine import (
    EnglishGrammarEngine, NounPhraseData, VerbPhraseData,
    Number, Person, Gender, SentenceType, Tense, DeterminerType
)


# ============================================================
# STYLE CONFIGURATION
# ============================================================

class StyleConfig:
    """Application styling constants."""
    # Colors
    BG_MAIN = "#E8F4F8"  # Light blue-gray background
    BG_CARD = "#FFFFFF"  # White card background
    PRIMARY = "#2196F3"  # Primary blue
    PRIMARY_DARK = "#1976D2"  # Darker blue for hover
    SECONDARY = "#4CAF50"  # Green for success
    TEXT_PRIMARY = "#212121"  # Dark gray text
    TEXT_SECONDARY = "#757575"  # Light gray text
    ACCENT = "#FF5722"  # Orange accent
    ERROR = "#F44336"  # Red for errors
    
    # Fonts
    FONT_HEADER = ("Segoe UI", 18, "bold")
    FONT_SUBHEADER = ("Segoe UI", 14, "bold")
    FONT_BODY = ("Segoe UI", 11)
    FONT_BODY_BOLD = ("Segoe UI", 11, "bold")
    FONT_BUTTON = ("Segoe UI", 11, "bold")
    FONT_RESULT = ("Segoe UI", 20, "bold")
    FONT_SMALL = ("Segoe UI", 9)


# ============================================================
# MAPPING DICTIONARIES
# ============================================================

MAP_NUMBER = {
    "Singular (one)": Number.SINGULAR,
    "Plural (many)": Number.PLURAL
}

MAP_PERSON = {
    "1st (I/we)": Person.FIRST,
    "2nd (you)": Person.SECOND,
    "3rd (he/she/it/they)": Person.THIRD
}

MAP_GENDER = {
    "Male (he)": Gender.MALE,
    "Female (she)": Gender.FEMALE,
    "Neutral (it)": Gender.NEUTRAL
}

MAP_DETERMINER = {
    "None": DeterminerType.NONE,
    "the (definite)": DeterminerType.DEFINITE,
    "a/an (indefinite)": DeterminerType.INDEFINITE,
    "my/your/his/her (possessive)": DeterminerType.POSSESSIVE,
    "this/these (near)": DeterminerType.DEMONSTRATIVE_NEAR,
    "that/those (far)": DeterminerType.DEMONSTRATIVE_FAR
}

MAP_POSSESSIVE = {
    "my": "1sg",
    "your": "2sg",
    "his": "3sg_male",
    "her": "3sg_female",
    "its": "3sg_neutral",
    "our": "1pl",
    "their": "3pl"
}

MAP_SENTENCE_TYPE = {
    "Affirmative (+)": SentenceType.AFFIRMATIVE,
    "Negative (-)": SentenceType.NEGATIVE,
    "Interrogative (?)": SentenceType.INTERROGATIVE,
    "Imperative (!)": SentenceType.IMPERATIVE,
    "Conditional (would)": SentenceType.CONDITIONAL
}

MAP_TENSE = {
    "Present Simple": Tense.PRESENT_SIMPLE,
    "Past Simple": Tense.PAST_SIMPLE,
    "Future Simple": Tense.FUTURE_SIMPLE,
    "Present Continuous": Tense.PRESENT_CONTINUOUS,
    "Past Continuous": Tense.PAST_CONTINUOUS,
    "Present Perfect": Tense.PRESENT_PERFECT,
    "Can (ability)": Tense.MODAL_CAN,
    "Must (obligation)": Tense.MODAL_MUST,
    "Should (advice)": Tense.MODAL_SHOULD
}


# ============================================================
# CUSTOM WIDGETS
# ============================================================

class HeaderLabel(tk.Label):
    """Custom styled header label."""
    def __init__(self, parent, text, **kwargs):
        kwargs.setdefault('font', StyleConfig.FONT_HEADER)
        kwargs.setdefault('bg', StyleConfig.BG_CARD)
        kwargs.setdefault('fg', StyleConfig.PRIMARY)
        super().__init__(parent, text=text, **kwargs)


class SubheaderLabel(tk.Label):
    """Custom styled subheader label."""
    def __init__(self, parent, text, **kwargs):
        kwargs.setdefault('font', StyleConfig.FONT_SUBHEADER)
        kwargs.setdefault('bg', StyleConfig.BG_CARD)
        kwargs.setdefault('fg', StyleConfig.TEXT_PRIMARY)
        super().__init__(parent, text=text, **kwargs)


class BodyLabel(tk.Label):
    """Custom styled body label."""
    def __init__(self, parent, text, **kwargs):
        kwargs.setdefault('font', StyleConfig.FONT_BODY)
        kwargs.setdefault('bg', StyleConfig.BG_CARD)
        kwargs.setdefault('fg', StyleConfig.TEXT_PRIMARY)
        super().__init__(parent, text=text, **kwargs)


class StyledButton(tk.Button):
    """Custom styled button with hover effect."""
    def __init__(self, parent, text, command=None, style="primary", **kwargs):
        if style == "primary":
            bg = StyleConfig.PRIMARY
            fg = "white"
            hover_bg = StyleConfig.PRIMARY_DARK
        elif style == "secondary":
            bg = StyleConfig.SECONDARY
            fg = "white"
            hover_bg = "#388E3C"
        else:
            bg = "#E0E0E0"
            fg = StyleConfig.TEXT_PRIMARY
            hover_bg = "#BDBDBD"
        
        super().__init__(
            parent, text=text, command=command,
            font=StyleConfig.FONT_BUTTON,
            bg=bg, fg=fg,
            relief="flat",
            cursor="hand2",
            padx=20, pady=10,
            **kwargs
        )
        
        self.bind("<Enter>", lambda e: self.config(bg=hover_bg))
        self.bind("<Leave>", lambda e: self.config(bg=bg))


class InfoCard(tk.Frame):
    """Information card with border."""
    def __init__(self, parent, title, content, **kwargs):
        super().__init__(parent, bg=StyleConfig.BG_CARD, **kwargs)
        
        # Title
        title_lbl = tk.Label(
            self, text=title,
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.PRIMARY
        )
        title_lbl.pack(anchor="w", pady=(5, 2))
        
        # Content
        content_lbl = tk.Label(
            self, text=content,
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY,
            wraplength=400,
            justify="left"
        )
        content_lbl.pack(anchor="w", pady=(0, 5))


# ============================================================
# MAIN APPLICATION
# ============================================================

class SentenceBuilderApp(tk.Tk):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Generator Zdań Angielskich - Nauka Gramatyki SVO")
        self.geometry("1000x850")
        self.minsize(900, 800)
        self.configure(bg=StyleConfig.BG_MAIN)
        self.resizable(True, True)
        
        # Center window
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"+{x}+{y}")
        
        # Initialize grammar engine
        self.engine = EnglishGrammarEngine()
        
        # Initialize data storage
        self.subject_data = None
        self.verb_data = None
        self.object_data = None
        
        # Configure styles
        self._configure_styles()
        
        # Create main container
        self._create_main_container()
        
        # Create pages
        self._create_pages()
        
        # Show start page
        self.show_page("StartPage")
    
    def _configure_styles(self):
        """Configure ttk styles."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Frame style
        self.style.configure("Card.TFrame", background=StyleConfig.BG_CARD)
        
        # LabelFrame style
        self.style.configure(
            "Card.TLabelframe",
            background=StyleConfig.BG_CARD,
            borderwidth=2,
            relief="groove"
        )
        self.style.configure(
            "Card.TLabelframe.Label",
            font=StyleConfig.FONT_SUBHEADER,
            background=StyleConfig.BG_CARD,
            foreground=StyleConfig.PRIMARY
        )
        
        # Combobox style
        self.style.configure(
            "TCombobox",
            padding=8,
            font=StyleConfig.FONT_BODY
        )
        self.style.map('TCombobox', fieldbackground=[('readonly', 'white')])
        
        # Radiobutton style
        self.style.configure(
            "TRadiobutton",
            font=StyleConfig.FONT_BODY,
            background=StyleConfig.BG_CARD
        )
        
        # Checkbutton style
        self.style.configure(
            "TCheckbutton",
            font=StyleConfig.FONT_BODY,
            background=StyleConfig.BG_CARD
        )
    
    def _create_main_container(self):
        """Create the main container structure."""
        # Outer frame with background color
        self.outer_frame = tk.Frame(self, bg=StyleConfig.BG_MAIN)
        self.outer_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Card frame (white background)
        self.card_frame = tk.Frame(
            self.outer_frame,
            bg=StyleConfig.BG_CARD,
            relief="raised",
            bd=1
        )
        self.card_frame.pack(fill="both", expand=True)
        
        # Container for pages
        self.container = tk.Frame(self.card_frame, bg=StyleConfig.BG_CARD)
        self.container.pack(fill="both", expand=True, padx=30, pady=30)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
    
    def _create_pages(self):
        """Create all application pages."""
        self.pages = {}
        
        page_classes = [
            StartPage,
            SubjectPage,
            VerbPage,
            ObjectPage,
            ResultPage
        ]
        
        for PageClass in page_classes:
            page_name = PageClass.__name__
            page = PageClass(parent=self.container, controller=self)
            self.pages[page_name] = page
            page.grid(row=0, column=0, sticky="nsew")
    
    def show_page(self, page_name):
        """Show a specific page."""
        page = self.pages[page_name]
        page.tkraise()
        
        if hasattr(page, "on_show"):
            page.on_show()
    
    def reset_data(self):
        """Reset all sentence data."""
        self.subject_data = None
        self.verb_data = None
        self.object_data = None


# ============================================================
# PAGE CLASSES
# ============================================================

class StartPage(tk.Frame):
    """Welcome/start page."""
    
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleConfig.BG_CARD)
        self.controller = controller
        
        # Center content
        content = tk.Frame(self, bg=StyleConfig.BG_CARD)
        content.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        HeaderLabel(content, text="🇬🇧 Generator Zdań Angielskich").pack(pady=(0, 10))
        
        # Subtitle
        SubheaderLabel(
            content, 
            text="Nauka Gramatyki SVO (Podmiot-Orzeczenie-Dopełnienie)"
        ).pack(pady=(0, 30))
        
        # Description
        desc_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        desc_frame.pack(pady=20)
        
        info_text = """
Ta aplikacja poprowadzi Cię krok po kroku przez budowanie
gramatycznie poprawnych zdan angielskich.

Nauczysz sie:
  - Konstrukcji podmiotu (rzeczowniki, zaimki, przymiotniki)
  - Odmiany czasownikow (czasy, typy zdan)
  - Konstrukcji dopelnienia
  - Wlasciwego szyku wyrazow i zgodnosci gramatycznej

Program wygeneruje poprawna forme zdania
na podstawie Twoich wyborow!
        """
        
        BodyLabel(desc_frame, text=info_text, justify="left").pack()
        
        # Vocabulary info
        vocab = controller.engine.get_vocabulary_summary()
        vocab_text = f"\nDostepne slownictwo:\n{vocab['nouns']} rzeczownikow, {vocab['adjectives']} przymiotnikow, {vocab['verbs']} czasownikow"
        BodyLabel(content, text=vocab_text, fg=StyleConfig.TEXT_SECONDARY).pack(pady=10)
        
        # Start button
        StyledButton(
            content,
            text="ROZPOCZNIJ BUDOWANIE",
            command=lambda: controller.show_page("SubjectPage"),
            style="primary"
        ).pack(pady=30)


class NounPhrasePage(tk.Frame):
    """Base class for noun phrase configuration (Subject/Object)."""
    
    def __init__(self, parent, controller, role="subject"):
        super().__init__(parent, bg=StyleConfig.BG_CARD)
        self.controller = controller
        self.role = role
        self.role_name = "SUBJECT" if role == "subject" else "OBJECT"
        
        # Header
        if role == "subject":
            header_text = "Krok: PODMIOT (Kto/Co wykonuje czynność)"
        else:
            header_text = "Krok: DOPEŁNIENIE (Kto/Co otrzymuje czynność)"
        
        HeaderLabel(self, text=header_text).pack(pady=(0, 15), anchor="w")
        
        # Main content frame
        main_frame = tk.Frame(self, bg=StyleConfig.BG_CARD)
        main_frame.pack(fill="both", expand=True)
        
        # === Type Selection ===
        type_frame = ttk.LabelFrame(main_frame, text="Typ Słowa", style="Card.TLabelframe")
        type_frame.pack(fill="x", pady=8, padx=5)
        
        self.type_var = tk.StringVar(value="noun")
        
        type_inner = tk.Frame(type_frame, bg=StyleConfig.BG_CARD)
        type_inner.pack(fill="x", padx=15, pady=8)
        
        ttk.Radiobutton(
            type_inner, text="Rzeczownik (np. 'student', 'the big dog')",
            variable=self.type_var, value="noun",
            command=self._on_type_change
        ).pack(anchor="w", pady=2)
        
        ttk.Radiobutton(
            type_inner, text="Zaimek (np. 'I', 'he', 'they')",
            variable=self.type_var, value="pronoun",
            command=self._on_type_change
        ).pack(anchor="w", pady=2)
        
        # === Grammar Properties ===
        props_frame = ttk.LabelFrame(main_frame, text="Właściwości Gramatyczne", style="Card.TLabelframe")
        props_frame.pack(fill="x", pady=8, padx=5)
        
        props_inner = tk.Frame(props_frame, bg=StyleConfig.BG_CARD)
        props_inner.pack(fill="x", padx=15, pady=8)
        
        # Number
        BodyLabel(props_inner, text="Liczba:").grid(row=0, column=0, sticky="w", pady=5)
        self.number_var = tk.StringVar(value="Singular (one)")
        self.number_cb = ttk.Combobox(
            props_inner, textvariable=self.number_var,
            values=list(MAP_NUMBER.keys()), state="readonly", width=25
        )
        self.number_cb.grid(row=0, column=1, sticky="w", padx=10, pady=5)
        
        # Person (for pronouns)
        BodyLabel(props_inner, text="Osoba:").grid(row=1, column=0, sticky="w", pady=5)
        self.person_var = tk.StringVar(value="3rd (he/she/it/they)")
        self.person_cb = ttk.Combobox(
            props_inner, textvariable=self.person_var,
            values=list(MAP_PERSON.keys()), state="disabled", width=25
        )
        self.person_cb.grid(row=1, column=1, sticky="w", padx=10, pady=5)
        
        # Gender (for 3rd person singular pronouns)
        BodyLabel(props_inner, text="Rodzaj:").grid(row=2, column=0, sticky="w", pady=5)
        self.gender_var = tk.StringVar(value="Neutral (it)")
        self.gender_cb = ttk.Combobox(
            props_inner, textvariable=self.gender_var,
            values=list(MAP_GENDER.keys()), state="disabled", width=25
        )
        self.gender_cb.grid(row=2, column=1, sticky="w", padx=10, pady=5)
        
        # === Noun Details ===
        self.noun_frame = ttk.LabelFrame(main_frame, text="Szczegóły Rzeczownika", style="Card.TLabelframe")
        self.noun_frame.pack(fill="x", pady=8, padx=5)
        
        noun_inner = tk.Frame(self.noun_frame, bg=StyleConfig.BG_CARD)
        noun_inner.pack(fill="x", padx=15, pady=8)
        
        # Noun selection
        BodyLabel(noun_inner, text="Wybierz rzeczownik:").grid(row=0, column=0, sticky="w", pady=5)
        self.noun_var = tk.StringVar()
        self.noun_cb = ttk.Combobox(
            noun_inner, textvariable=self.noun_var,
            values=controller.engine.nouns, state="readonly", width=25
        )
        self.noun_cb.grid(row=0, column=1, sticky="w", padx=10, pady=5)
        self.noun_cb.current(0)
        
        # Determiner
        BodyLabel(noun_inner, text="Określnik:").grid(row=1, column=0, sticky="w", pady=5)
        self.det_var = tk.StringVar(value="the (definite)")
        self.det_cb = ttk.Combobox(
            noun_inner, textvariable=self.det_var,
            values=list(MAP_DETERMINER.keys()), state="readonly", width=25
        )
        self.det_cb.grid(row=1, column=1, sticky="w", padx=10, pady=5)
        self.det_cb.bind("<<ComboboxSelected>>", self._on_det_change)
        
        # Possessive person (shown when possessive is selected)
        self.poss_label = BodyLabel(noun_inner, text="Dzierżawczy:")
        self.poss_var = tk.StringVar(value="my")
        self.poss_cb = ttk.Combobox(
            noun_inner, textvariable=self.poss_var,
            values=list(MAP_POSSESSIVE.keys()), state="readonly", width=25
        )
        
        # Adjective
        self.adj_var = tk.BooleanVar()
        self.adj_check = ttk.Checkbutton(
            noun_inner, text="Dodać przymiotnik?",
            variable=self.adj_var, command=self._on_adj_change
        )
        self.adj_check.grid(row=3, column=0, sticky="w", pady=5)
        
        self.adj_word_var = tk.StringVar()
        self.adj_cb = ttk.Combobox(
            noun_inner, textvariable=self.adj_word_var,
            values=controller.engine.adjectives, state="disabled", width=25
        )
        self.adj_cb.grid(row=3, column=1, sticky="w", padx=10, pady=5)
        self.adj_cb.current(0)
        
        # === Navigation ===
        nav_frame = tk.Frame(self, bg=StyleConfig.BG_CARD)
        nav_frame.pack(side="bottom", fill="x", pady=15, padx=10)
        
        # Back button (except for subject)
        if role != "subject":
            StyledButton(
                nav_frame, text="← Wstecz",
                command=self._go_back,
                style="other"
            ).pack(side="left", padx=5)
        
        # Next/Finish button
        if role == "object":
            btn_text = "GENERUJ ZDANIE"
            btn_style = "secondary"
            next_page = "ResultPage"
        else:
            btn_text = "DALEJ: CZASOWNIK"
            btn_style = "primary"
            next_page = "VerbPage"
        
        StyledButton(
            nav_frame, text=btn_text,
            command=lambda: self._save_and_next(next_page),
            style=btn_style
        ).pack(side="right", padx=5)
        
        # Initial state
        self._on_type_change()
    
    def _on_type_change(self):
        """Handle word type change."""
        is_noun = self.type_var.get() == "noun"
        
        if is_noun:
            self.noun_cb.config(state="readonly")
            self.det_cb.config(state="readonly")
            self.adj_check.config(state="normal")
            self._on_adj_change()
            self.person_cb.config(state="disabled")
            self.gender_cb.config(state="disabled")
        else:
            self.noun_cb.config(state="disabled")
            self.det_cb.config(state="disabled")
            self.adj_check.config(state="disabled")
            self.adj_cb.config(state="disabled")
            self.person_cb.config(state="readonly")
            self.gender_cb.config(state="readonly")
        
        self._on_det_change(None)
    
    def _on_det_change(self, event):
        """Handle determiner change."""
        is_possessive = "possessive" in self.det_var.get().lower()
        
        if is_possessive and self.type_var.get() == "noun":
            self.poss_label.grid(row=2, column=0, sticky="w", pady=8)
            self.poss_cb.grid(row=2, column=1, sticky="w", padx=10, pady=8)
            self.poss_cb.config(state="readonly")
        else:
            self.poss_label.grid_forget()
            self.poss_cb.grid_forget()
    
    def _on_adj_change(self):
        """Handle adjective checkbox change."""
        if self.adj_var.get() and self.type_var.get() == "noun":
            self.adj_cb.config(state="readonly")
        else:
            self.adj_cb.config(state="disabled")
    
    def _go_back(self):
        """Go to previous page."""
        if self.role == "object":
            self.controller.show_page("VerbPage")
    
    def _save_and_next(self, next_page):
        """Save data and go to next page."""
        data = NounPhraseData(
            phrase_type=self.type_var.get(),
            word=self.noun_var.get(),
            number=MAP_NUMBER.get(self.number_var.get(), Number.SINGULAR),
            person=MAP_PERSON.get(self.person_var.get(), Person.THIRD),
            gender=MAP_GENDER.get(self.gender_var.get(), Gender.NEUTRAL),
            determiner_type=MAP_DETERMINER.get(self.det_var.get(), DeterminerType.DEFINITE),
            has_adjective=self.adj_var.get(),
            adjective=self.adj_word_var.get() if self.adj_var.get() else "",
            possessive_person=MAP_POSSESSIVE.get(self.poss_var.get(), "1sg")
        )
        
        if self.role == "subject":
            self.controller.subject_data = data
        else:
            self.controller.object_data = data
        
        self.controller.show_page(next_page)


class SubjectPage(NounPhrasePage):
    """Subject configuration page."""
    def __init__(self, parent, controller):
        super().__init__(parent, controller, role="subject")


class ObjectPage(NounPhrasePage):
    """Object configuration page."""
    def __init__(self, parent, controller):
        super().__init__(parent, controller, role="object")


class VerbPage(tk.Frame):
    """Verb configuration page."""
    
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleConfig.BG_CARD)
        self.controller = controller
        
        # Header
        HeaderLabel(self, text="Krok: CZASOWNIK (Czynność)").pack(pady=(0, 15), anchor="w")
        
        # Main content
        main_frame = tk.Frame(self, bg=StyleConfig.BG_CARD)
        main_frame.pack(fill="both", expand=True)
        
        # === Verb Selection ===
        verb_frame = ttk.LabelFrame(main_frame, text="Wybierz Czasownik", style="Card.TLabelframe")
        verb_frame.pack(fill="x", pady=8, padx=5)
        
        verb_inner = tk.Frame(verb_frame, bg=StyleConfig.BG_CARD)
        verb_inner.pack(fill="x", padx=15, pady=8)
        
        BodyLabel(verb_inner, text="Wybierz czynność:").grid(row=0, column=0, sticky="w", pady=5)
        self.verb_var = tk.StringVar()
        self.verb_cb = ttk.Combobox(
            verb_inner, textvariable=self.verb_var,
            values=controller.engine.verbs, state="readonly", width=25
        )
        self.verb_cb.grid(row=0, column=1, sticky="w", padx=10, pady=5)
        self.verb_cb.current(0)
        
        # === Sentence Type ===
        type_frame = ttk.LabelFrame(main_frame, text="Typ Zdania", style="Card.TLabelframe")
        type_frame.pack(fill="x", pady=8, padx=5)
        
        type_inner = tk.Frame(type_frame, bg=StyleConfig.BG_CARD)
        type_inner.pack(fill="x", padx=15, pady=10)
        
        self.sentence_type_var = tk.StringVar(value="Affirmative (+)")
        
        row = 0
        for i, (label, _) in enumerate(MAP_SENTENCE_TYPE.items()):
            ttk.Radiobutton(
                type_inner, text=label,
                variable=self.sentence_type_var, value=label
            ).grid(row=row, column=i % 3, sticky="w", pady=5, padx=10)
            if (i + 1) % 3 == 0:
                row += 1
        
        # === Tense ===
        tense_frame = ttk.LabelFrame(main_frame, text="Czas (Kiedy)", style="Card.TLabelframe")
        tense_frame.pack(fill="x", pady=8, padx=5)
        
        tense_inner = tk.Frame(tense_frame, bg=StyleConfig.BG_CARD)
        tense_inner.pack(fill="x", padx=15, pady=8)
        
        BodyLabel(tense_inner, text="Wybierz czas:").grid(row=0, column=0, sticky="w", pady=5)
        self.tense_var = tk.StringVar(value="Present Simple")
        self.tense_cb = ttk.Combobox(
            tense_inner, textvariable=self.tense_var,
            values=list(MAP_TENSE.keys()), state="readonly", width=30
        )
        self.tense_cb.grid(row=0, column=1, sticky="w", padx=10, pady=8)
        
        # Tense explanation
        tense_info = """
Przykłady czasów:
• Present Simple (teraźniejszy prosty): I eat an apple. / He eats an apple.
• Past Simple (przeszły prosty): I ate an apple.
• Future Simple (przyszły prosty): I will eat an apple.
• Present Continuous (teraźniejszy ciągły): I am eating an apple.
• Present Perfect (teraźniejszy dokonany): I have eaten an apple.
        """
        BodyLabel(
            tense_inner, text=tense_info,
            fg=StyleConfig.TEXT_SECONDARY, justify="left"
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=10)
        
        # === Navigation ===
        nav_frame = tk.Frame(self, bg=StyleConfig.BG_CARD)
        nav_frame.pack(side="bottom", fill="x", pady=15, padx=10)
        
        StyledButton(
            nav_frame, text="← Wstecz",
            command=lambda: controller.show_page("SubjectPage"),
            style="other"
        ).pack(side="left", padx=5)
        
        StyledButton(
            nav_frame, text="DALEJ: DOPELNIENIE",
            command=self._save_and_next,
            style="primary"
        ).pack(side="right", padx=5)
    
    def _save_and_next(self):
        """Save verb data and go to next page."""
        data = VerbPhraseData(
            word=self.verb_var.get(),
            tense=MAP_TENSE.get(self.tense_var.get(), Tense.PRESENT_SIMPLE),
            sentence_type=MAP_SENTENCE_TYPE.get(self.sentence_type_var.get(), SentenceType.AFFIRMATIVE)
        )
        
        self.controller.verb_data = data
        self.controller.show_page("ObjectPage")


class ResultPage(tk.Frame):
    """Result/sentence display page."""
    
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleConfig.BG_CARD)
        self.controller = controller
        
        # Header
        HeaderLabel(self, text="Twoje Zdanie").pack(pady=(20, 30))
        
        # Result display
        result_frame = tk.Frame(self, bg=StyleConfig.PRIMARY, padx=3, pady=3)
        result_frame.pack(fill="x", padx=40, pady=10)
        
        self.result_text = tk.Text(
            result_frame,
            height=2,
            font=StyleConfig.FONT_RESULT,
            bg="#F5F5F5",
            fg=StyleConfig.TEXT_PRIMARY,
            relief="flat",
            padx=20,
            pady=20,
            wrap="word"
        )
        self.result_text.pack(fill="both", expand=True)
        
        # Analysis frame
        analysis_frame = ttk.LabelFrame(self, text="Analiza Zdania", style="Card.TLabelframe")
        analysis_frame.pack(fill="x", pady=20, padx=40)
        
        self.analysis_text = tk.Text(
            analysis_frame,
            height=8,
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_PRIMARY,
            relief="flat",
            padx=15,
            pady=10,
            wrap="word"
        )
        self.analysis_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Navigation
        nav_frame = tk.Frame(self, bg=StyleConfig.BG_CARD)
        nav_frame.pack(side="bottom", fill="x", pady=30)
        
        StyledButton(
            nav_frame, text="← Wróć do Dopełnienia",
            command=lambda: controller.show_page("ObjectPage"),
            style="other"
        ).pack(side="left", padx=5)
        
        StyledButton(
            nav_frame, text="Nowe Zdanie",
            command=self._restart,
            style="secondary"
        ).pack(side="right", padx=5)
    
    def on_show(self):
        """Called when page is shown - generate and display sentence."""
        if not all([self.controller.subject_data, self.controller.verb_data, self.controller.object_data]):
            messagebox.showerror("Błąd", "Brakuje danych zdania!")
            return
        
        # Generate sentence
        engine = self.controller.engine
        sentence = engine.build_sentence(
            self.controller.subject_data,
            self.controller.verb_data,
            self.controller.object_data
        )
        
        # Display sentence
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, sentence)
        self.result_text.tag_configure("center", justify="center")
        self.result_text.tag_add("center", "1.0", "end")
        self.result_text.config(state="disabled")
        
        # Generate analysis
        analysis = self._generate_analysis()
        
        self.analysis_text.config(state="normal")
        self.analysis_text.delete("1.0", tk.END)
        self.analysis_text.insert(tk.END, analysis)
        self.analysis_text.config(state="disabled")
    
    def _generate_analysis(self):
        """Generate sentence structure analysis."""
        subj = self.controller.subject_data
        verb = self.controller.verb_data
        obj = self.controller.object_data
        
        engine = self.controller.engine
        
        lines = []
        lines.append("ANALIZA STRUKTURY:")
        lines.append("")
        
        # Subject analysis
        subj_phrase = engine.build_noun_phrase(subj, "subject")
        lines.append(f"PODMIOT: \"{subj_phrase}\"")
        if subj.phrase_type == "noun":
            lines.append(f"   • Typ: Fraza rzeczownikowa")
            lines.append(f"   • Liczba: {subj.number.value}")
            lines.append(f"   • Określnik: {subj.determiner_type.value}")
            if subj.has_adjective:
                lines.append(f"   • Przymiotnik: {subj.adjective}")
        else:
            lines.append(f"   • Typ: Zaimek")
            lines.append(f"   • Osoba: {subj.person.value}")
            lines.append(f"   • Liczba: {subj.number.value}")
        
        lines.append("")
        
        # Verb analysis
        verb_result = engine.build_verb_phrase(verb, subj)
        lines.append(f"CZASOWNIK: \"{verb.word}\" -> \"{verb_result['main']}\"")
        lines.append(f"   • Czas: {verb.tense.value}")
        lines.append(f"   • Typ zdania: {verb.sentence_type.value}")
        if verb_result.get('aux'):
            lines.append(f"   • Czasownik posiłkowy: {verb_result['aux']}")
        
        lines.append("")
        
        # Object analysis
        obj_phrase = engine.build_noun_phrase(obj, "object")
        lines.append(f"DOPELNIENIE: \"{obj_phrase}\"")
        if obj.phrase_type == "noun":
            lines.append(f"   • Typ: Fraza rzeczownikowa")
            lines.append(f"   • Liczba: {obj.number.value}")
        else:
            lines.append(f"   • Typ: Zaimek")
        
        return "\n".join(lines)
    
    def _restart(self):
        """Start over with a new sentence."""
        self.controller.reset_data()
        self.controller.show_page("StartPage")


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def main():
    """Main entry point."""
    app = SentenceBuilderApp()
    app.mainloop()


if __name__ == "__main__":
    main()
