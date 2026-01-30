"""
Project 3: Semantic Analysis - GUI Application
===============================================
Interactive Tkinter GUI for analyzing semantic validity
of word collocations based on corpus evidence.

Features:
- Adjective + Noun combination analysis
- Verb + Object combination analysis
- Color-coded validity indicators
- Corpus-based evidence display
"""

import tkinter as tk
from tkinter import ttk, messagebox
from semantic_analyzer import (
    SemanticAnalyzer, SemanticValidity, CollocationResult
)


# ============================================================
# STYLE CONFIGURATION
# ============================================================

class StyleConfig:
    """Application styling constants."""
    # Background colors
    BG_MAIN = "#F5F5F5"
    BG_CARD = "#FFFFFF"
    
    # Validity colors
    COLOR_INVALID = "#FF5252"      # Red - no evidence
    COLOR_RARE = "#FFB74D"         # Orange - 1 occurrence
    COLOR_POSSIBLE = "#81C784"     # Light green - 2-5 occurrences
    COLOR_COMMON = "#4CAF50"       # Green - 6-10 occurrences
    COLOR_VERY_COMMON = "#2196F3"  # Blue - 11+ occurrences
    
    # Text colors
    TEXT_PRIMARY = "#212121"
    TEXT_SECONDARY = "#757575"
    
    # Fonts
    FONT_HEADER = ("Segoe UI", 20, "bold")
    FONT_SUBHEADER = ("Segoe UI", 14, "bold")
    FONT_BODY = ("Segoe UI", 11)
    FONT_BODY_BOLD = ("Segoe UI", 11, "bold")
    FONT_RESULT = ("Segoe UI", 18, "bold")
    FONT_SMALL = ("Segoe UI", 9)


# ============================================================
# VALIDITY COLOR MAPPING
# ============================================================

VALIDITY_COLORS = {
    SemanticValidity.INVALID: StyleConfig.COLOR_INVALID,
    SemanticValidity.RARE: StyleConfig.COLOR_RARE,
    SemanticValidity.POSSIBLE: StyleConfig.COLOR_POSSIBLE,
    SemanticValidity.COMMON: StyleConfig.COLOR_COMMON,
    SemanticValidity.VERY_COMMON: StyleConfig.COLOR_VERY_COMMON
}

VALIDITY_LABELS = {
    SemanticValidity.INVALID: "Brak dowodow (Niepoprawne)",
    SemanticValidity.RARE: "Bardzo rzadkie (1 wystapienie)",
    SemanticValidity.POSSIBLE: "Mozliwe (2-5 wystapien)",
    SemanticValidity.COMMON: "Czeste (6-10 wystapien)",
    SemanticValidity.VERY_COMMON: "Bardzo czeste (11+ wystapien)"
}


# ============================================================
# MAIN APPLICATION
# ============================================================

class SemanticAnalysisApp(tk.Tk):
    """Main application window for semantic analysis."""
    
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Analiza Semantyczna - Sprawdzanie Kolokacji")
        self.geometry("1000x800")
        self.configure(bg=StyleConfig.BG_MAIN)
        
        # Initialize analyzer
        self.analyzer = SemanticAnalyzer()
        self.analyzer.generate_sample_data()  # Load sample data
        
        # Try to load corpus data
        self._try_load_corpus()
        
        # Create UI
        self._create_widgets()
    
    def _try_load_corpus(self):
        """Try to load corpus data from various paths."""
        import os
        # Get directory of this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(script_dir)
        
        possible_paths = [
            os.path.join(parent_dir, "word_counts.pkl"),
            os.path.join(script_dir, "word_counts.pkl"),
            "e:/AGH/ISI_semestr5/NLP/swedish/word_counts.pkl",
            "e:/AGH/ISI_semestr5/NLP/swedish/nlp_projects_all/word_counts.pkl",
            "../../word_counts.pkl",
            "../word_counts.pkl",
            "word_counts.pkl"
        ]
        
        for path in possible_paths:
            if self.analyzer.load_corpus_data(path):
                print(f"Loaded corpus from {path}")
                return
    
    def _create_widgets(self):
        """Create all UI widgets."""
        # Main container
        main_frame = tk.Frame(self, bg=StyleConfig.BG_MAIN)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        header = tk.Label(
            main_frame,
            text="🔍 Analizator Kolokacji Semantycznych",
            font=StyleConfig.FONT_HEADER,
            bg=StyleConfig.BG_MAIN,
            fg=StyleConfig.TEXT_PRIMARY
        )
        header.pack(pady=(0, 10))
        
        subtitle = tk.Label(
            main_frame,
            text="Sprawdź czy kombinacje słów są semantycznie poprawne na podstawie korpusu",
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_MAIN,
            fg=StyleConfig.TEXT_SECONDARY
        )
        subtitle.pack(pady=(0, 20))
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill="both", expand=True)
        
        # Create tabs
        self._create_adjective_noun_tab()
        self._create_verb_object_tab()
        self._create_legend_tab()
    
    def _create_adjective_noun_tab(self):
        """Create adjective-noun analysis tab."""
        tab = tk.Frame(self.notebook, bg=StyleConfig.BG_CARD)
        self.notebook.add(tab, text="  Przymiotnik + Rzeczownik  ")
        
        # Content frame
        content = tk.Frame(tab, bg=StyleConfig.BG_CARD)
        content.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Title
        tk.Label(
            content,
            text="Analiza Kolokacji: Przymiotnik + Rzeczownik",
            font=StyleConfig.FONT_SUBHEADER,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_PRIMARY
        ).pack(anchor="w", pady=(0, 20))
        
        # Selection frame
        select_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        select_frame.pack(fill="x", pady=10)
        
        # Adjective selection
        adj_frame = tk.Frame(select_frame, bg=StyleConfig.BG_CARD)
        adj_frame.pack(side="left", padx=(0, 30))
        
        tk.Label(
            adj_frame,
            text="Wybierz przymiotnik:",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w")
        
        self.adj_var = tk.StringVar()
        adj_list = sorted(self.analyzer.adjectives.keys())
        self.adj_combo = ttk.Combobox(
            adj_frame,
            textvariable=self.adj_var,
            values=adj_list,
            state="readonly",
            width=25,
            font=StyleConfig.FONT_BODY
        )
        self.adj_combo.pack(pady=5)
        self.adj_combo.current(0)
        
        # Polish translation
        self.adj_pl_label = tk.Label(
            adj_frame,
            text="",
            font=StyleConfig.FONT_SMALL,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.adj_pl_label.pack(anchor="w")
        self.adj_combo.bind("<<ComboboxSelected>>", self._update_adj_translation)
        self._update_adj_translation(None)
        
        # Noun selection
        noun_frame = tk.Frame(select_frame, bg=StyleConfig.BG_CARD)
        noun_frame.pack(side="left")
        
        tk.Label(
            noun_frame,
            text="Wybierz rzeczownik:",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w")
        
        self.noun_var = tk.StringVar()
        noun_list = sorted(self.analyzer.nouns.keys())
        self.noun_combo = ttk.Combobox(
            noun_frame,
            textvariable=self.noun_var,
            values=noun_list,
            state="readonly",
            width=25,
            font=StyleConfig.FONT_BODY
        )
        self.noun_combo.pack(pady=5)
        self.noun_combo.current(0)
        
        # Polish translation
        self.noun_pl_label = tk.Label(
            noun_frame,
            text="",
            font=StyleConfig.FONT_SMALL,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.noun_pl_label.pack(anchor="w")
        self.noun_combo.bind("<<ComboboxSelected>>", self._update_noun_translation)
        self._update_noun_translation(None)
        
        # Analyze button
        analyze_btn = tk.Button(
            content,
            text="🔍 Analizuj Kolokację",
            font=StyleConfig.FONT_BODY_BOLD,
            bg="#2196F3",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self._analyze_adj_noun
        )
        analyze_btn.pack(pady=20)
        
        # Result frame
        self.adj_noun_result_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        self.adj_noun_result_frame.pack(fill="both", expand=True)
        
        # Phrase display
        self.adj_noun_phrase = tk.Label(
            self.adj_noun_result_frame,
            text="",
            font=StyleConfig.FONT_RESULT,
            bg=StyleConfig.BG_CARD
        )
        self.adj_noun_phrase.pack(pady=10)
        
        # Validity indicator
        self.adj_noun_validity = tk.Label(
            self.adj_noun_result_frame,
            text="",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        )
        self.adj_noun_validity.pack(pady=5)
        
        # Count
        self.adj_noun_count = tk.Label(
            self.adj_noun_result_frame,
            text="",
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.adj_noun_count.pack(pady=5)
        
        # Related combinations
        self.adj_noun_related = tk.Text(
            self.adj_noun_result_frame,
            height=8,
            font=StyleConfig.FONT_BODY,
            bg="#F5F5F5",
            relief="flat",
            padx=10,
            pady=10,
            state="disabled"
        )
        self.adj_noun_related.pack(fill="x", pady=10)
    
    def _create_verb_object_tab(self):
        """Create verb-object analysis tab."""
        tab = tk.Frame(self.notebook, bg=StyleConfig.BG_CARD)
        self.notebook.add(tab, text="  Czasownik + Dopełnienie  ")
        
        # Content frame
        content = tk.Frame(tab, bg=StyleConfig.BG_CARD)
        content.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Title
        tk.Label(
            content,
            text="Analiza: Czasownik Przechodni + Dopełnienie",
            font=StyleConfig.FONT_SUBHEADER,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_PRIMARY
        ).pack(anchor="w", pady=(0, 20))
        
        # Selection frame
        select_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        select_frame.pack(fill="x", pady=10)
        
        # Verb selection
        verb_frame = tk.Frame(select_frame, bg=StyleConfig.BG_CARD)
        verb_frame.pack(side="left", padx=(0, 30))
        
        tk.Label(
            verb_frame,
            text="Wybierz czasownik:",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w")
        
        self.verb_var = tk.StringVar()
        verb_list = sorted(self.analyzer.transitive_verbs.keys())
        self.verb_combo = ttk.Combobox(
            verb_frame,
            textvariable=self.verb_var,
            values=verb_list,
            state="readonly",
            width=25,
            font=StyleConfig.FONT_BODY
        )
        self.verb_combo.pack(pady=5)
        self.verb_combo.current(0)
        
        # Polish translation
        self.verb_pl_label = tk.Label(
            verb_frame,
            text="",
            font=StyleConfig.FONT_SMALL,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.verb_pl_label.pack(anchor="w")
        self.verb_combo.bind("<<ComboboxSelected>>", self._update_verb_translation)
        self._update_verb_translation(None)
        
        # Object selection
        obj_frame = tk.Frame(select_frame, bg=StyleConfig.BG_CARD)
        obj_frame.pack(side="left")
        
        tk.Label(
            obj_frame,
            text="Wybierz dopełnienie (rzeczownik):",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w")
        
        self.obj_var = tk.StringVar()
        obj_list = sorted(self.analyzer.nouns.keys())
        self.obj_combo = ttk.Combobox(
            obj_frame,
            textvariable=self.obj_var,
            values=obj_list,
            state="readonly",
            width=25,
            font=StyleConfig.FONT_BODY
        )
        self.obj_combo.pack(pady=5)
        self.obj_combo.current(0)
        
        # Polish translation
        self.obj_pl_label = tk.Label(
            obj_frame,
            text="",
            font=StyleConfig.FONT_SMALL,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.obj_pl_label.pack(anchor="w")
        self.obj_combo.bind("<<ComboboxSelected>>", self._update_obj_translation)
        self._update_obj_translation(None)
        
        # Analyze button
        analyze_btn = tk.Button(
            content,
            text="🔍 Analizuj Kolokację",
            font=StyleConfig.FONT_BODY_BOLD,
            bg="#4CAF50",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self._analyze_verb_obj
        )
        analyze_btn.pack(pady=20)
        
        # Result frame
        self.verb_obj_result_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        self.verb_obj_result_frame.pack(fill="both", expand=True)
        
        # Phrase display
        self.verb_obj_phrase = tk.Label(
            self.verb_obj_result_frame,
            text="",
            font=StyleConfig.FONT_RESULT,
            bg=StyleConfig.BG_CARD
        )
        self.verb_obj_phrase.pack(pady=10)
        
        # Validity indicator
        self.verb_obj_validity = tk.Label(
            self.verb_obj_result_frame,
            text="",
            font=StyleConfig.FONT_BODY_BOLD,
            bg=StyleConfig.BG_CARD
        )
        self.verb_obj_validity.pack(pady=5)
        
        # Count
        self.verb_obj_count = tk.Label(
            self.verb_obj_result_frame,
            text="",
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_SECONDARY
        )
        self.verb_obj_count.pack(pady=5)
        
        # Related combinations
        self.verb_obj_related = tk.Text(
            self.verb_obj_result_frame,
            height=8,
            font=StyleConfig.FONT_BODY,
            bg="#F5F5F5",
            relief="flat",
            padx=10,
            pady=10,
            state="disabled"
        )
        self.verb_obj_related.pack(fill="x", pady=10)
    
    def _create_legend_tab(self):
        """Create legend/help tab."""
        tab = tk.Frame(self.notebook, bg=StyleConfig.BG_CARD)
        self.notebook.add(tab, text="  Legenda i Pomoc  ")
        
        content = tk.Frame(tab, bg=StyleConfig.BG_CARD)
        content.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Title
        tk.Label(
            content,
            text="Legenda Kolorów Poprawności",
            font=StyleConfig.FONT_SUBHEADER,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w", pady=(0, 20))
        
        # Legend items
        legend_data = [
            (StyleConfig.COLOR_INVALID, "CZERWONY", "Brak dowodów (0 wystąpień)",
             "Kombinacja nie została znaleziona w korpusie. Może być niepoprawna lub bardzo nietypowa."),
            (StyleConfig.COLOR_RARE, "POMARAŃCZOWY", "Bardzo rzadkie (1 wystąpienie)",
             "Znalezione tylko raz w korpusie. Możliwe, ale rzadkie użycie."),
            (StyleConfig.COLOR_POSSIBLE, "JASNOZIELONY", "Możliwe (2-5 wystąpień)",
             "Znalezione kilka razy. To prawdopodobnie poprawna kombinacja."),
            (StyleConfig.COLOR_COMMON, "ZIELONY", "Częste (6-10 wystąpień)",
             "Często używana kombinacja. Zdecydowanie poprawna."),
            (StyleConfig.COLOR_VERY_COMMON, "NIEBIESKI", "Bardzo częste (11+ wystąpień)",
             "Bardzo częste w korpusie. Standardowe, pewne użycie.")
        ]
        
        for color, color_name, status, description in legend_data:
            frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
            frame.pack(fill="x", pady=8)
            
            # Color indicator
            indicator = tk.Label(
                frame,
                text="    ",
                bg=color,
                width=4,
                height=1
            )
            indicator.pack(side="left", padx=(0, 15))
            
            # Text
            text_frame = tk.Frame(frame, bg=StyleConfig.BG_CARD)
            text_frame.pack(side="left", fill="x")
            
            tk.Label(
                text_frame,
                text=f"{color_name}: {status}",
                font=StyleConfig.FONT_BODY_BOLD,
                bg=StyleConfig.BG_CARD,
                fg=StyleConfig.TEXT_PRIMARY
            ).pack(anchor="w")
            
            tk.Label(
                text_frame,
                text=description,
                font=StyleConfig.FONT_SMALL,
                bg=StyleConfig.BG_CARD,
                fg=StyleConfig.TEXT_SECONDARY
            ).pack(anchor="w")
        
        # Help text
        help_frame = tk.Frame(content, bg=StyleConfig.BG_CARD)
        help_frame.pack(fill="x", pady=30)
        
        tk.Label(
            help_frame,
            text="Jak używać",
            font=StyleConfig.FONT_SUBHEADER,
            bg=StyleConfig.BG_CARD
        ).pack(anchor="w", pady=(0, 10))
        
        help_text = """
1. Wybierz zakładkę dla typu analizy:
   • Przymiotnik + Rzeczownik: Sprawdź czy kombinacje przymiotnik-rzeczownik są naturalne
   • Czasownik + Dopełnienie: Sprawdź czy kombinacje czasownik-dopełnienie mają sens

2. Wybierz słowa z list rozwijanych

3. Kliknij "Analizuj Kolokację" aby zobaczyć wyniki

4. Kolor wskazuje jak pewni jesteśmy co do poprawności

5. Powiązane kombinacje są pokazane, aby pomóc znaleźć alternatywy

To narzędzie używa danych korpusu do określenia czy kombinacje słów
są powszechnie używane w języku naturalnym.
        """
        
        tk.Label(
            help_frame,
            text=help_text,
            font=StyleConfig.FONT_BODY,
            bg=StyleConfig.BG_CARD,
            fg=StyleConfig.TEXT_PRIMARY,
            justify="left"
        ).pack(anchor="w")
    
    def _update_adj_translation(self, event):
        """Update adjective Polish translation."""
        adj = self.adj_var.get()
        pl = self.analyzer.adjectives.get(adj, "")
        self.adj_pl_label.config(text=f"PL: {pl}")
    
    def _update_noun_translation(self, event):
        """Update noun Polish translation."""
        noun = self.noun_var.get()
        pl = self.analyzer.nouns.get(noun, "")
        self.noun_pl_label.config(text=f"PL: {pl}")
    
    def _update_verb_translation(self, event):
        """Update verb Polish translation."""
        verb = self.verb_var.get()
        pl = self.analyzer.transitive_verbs.get(verb, "")
        self.verb_pl_label.config(text=f"PL: {pl}")
    
    def _update_obj_translation(self, event):
        """Update object Polish translation."""
        obj = self.obj_var.get()
        pl = self.analyzer.nouns.get(obj, "")
        self.obj_pl_label.config(text=f"PL: {pl}")
    
    def _analyze_adj_noun(self):
        """Analyze adjective-noun combination."""
        adj = self.adj_var.get()
        noun = self.noun_var.get()
        
        if not adj or not noun:
            messagebox.showwarning("Ostrzeżenie", "Proszę wybrać przymiotnik i rzeczownik")
            return
        
        result = self.analyzer.analyze_adjective_noun(adj, noun)
        color = VALIDITY_COLORS[result.validity]
        label = VALIDITY_LABELS[result.validity]
        
        # Update display
        self.adj_noun_phrase.config(
            text=f'"{adj} {noun}"',
            fg=color
        )
        
        self.adj_noun_validity.config(
            text=label,
            fg=color
        )
        
        self.adj_noun_count.config(
            text=f"Znaleziono {result.count} wystąpień w korpusie"
        )
        
        # Show related combinations
        self.adj_noun_related.config(state="normal")
        self.adj_noun_related.delete("1.0", tk.END)
        
        # Get related nouns for this adjective
        related_nouns = self.analyzer.get_adjective_nouns(adj)[:10]
        if related_nouns:
            self.adj_noun_related.insert(tk.END, f"Częste rzeczowniki z '{adj}':\n")
            for n, count in related_nouns:
                self.adj_noun_related.insert(tk.END, f"  • {adj} {n} ({count})\n")
        
        # Get related adjectives for this noun
        related_adjs = self.analyzer.get_noun_adjectives(noun)[:10]
        if related_adjs:
            self.adj_noun_related.insert(tk.END, f"\nCzęste przymiotniki z '{noun}':\n")
            for a, count in related_adjs:
                self.adj_noun_related.insert(tk.END, f"  • {a} {noun} ({count})\n")
        
        self.adj_noun_related.config(state="disabled")
    
    def _analyze_verb_obj(self):
        """Analyze verb-object combination."""
        verb = self.verb_var.get()
        obj = self.obj_var.get()
        
        if not verb or not obj:
            messagebox.showwarning("Ostrzeżenie", "Proszę wybrać czasownik i dopełnienie")
            return
        
        result = self.analyzer.analyze_verb_object(verb, obj)
        color = VALIDITY_COLORS[result.validity]
        label = VALIDITY_LABELS[result.validity]
        
        # Update display
        self.verb_obj_phrase.config(
            text=f'"{verb} {obj}"',
            fg=color
        )
        
        self.verb_obj_validity.config(
            text=label,
            fg=color
        )
        
        self.verb_obj_count.config(
            text=f"Znaleziono {result.count} wystąpień w korpusie"
        )
        
        # Show related combinations
        self.verb_obj_related.config(state="normal")
        self.verb_obj_related.delete("1.0", tk.END)
        
        # Get related objects for this verb
        related_objs = self.analyzer.get_verb_objects(verb)[:10]
        if related_objs:
            self.verb_obj_related.insert(tk.END, f"Częste dopełnienia dla '{verb}':\n")
            for o, count in related_objs:
                self.verb_obj_related.insert(tk.END, f"  • {verb} {o} ({count})\n")
        else:
            self.verb_obj_related.insert(tk.END, f"Nie znaleziono częstych dopełnień dla '{verb}' w korpusie\n")
        
        self.verb_obj_related.config(state="disabled")


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def main():
    """Main entry point."""
    app = SemanticAnalysisApp()
    app.mainloop()


if __name__ == "__main__":
    main()
