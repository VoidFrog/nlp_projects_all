"""
Project 3: Semantic Analysis - NLTK-based Corpus Analysis
==========================================================
This module analyzes word relationships using NLTK's Brown corpus
and WordNet to determine semantic validity of word combinations.

Features:
- 100 English nouns and 100 adjectives with Polish translations
- Noun-adjective collocation analysis based on Brown corpus
- Transitive verb-noun object analysis
- Semantic validity scoring based on real corpus evidence
- WordNet integration for semantic relationships
"""

import nltk
from nltk.corpus import brown, wordnet as wn, reuters, gutenberg, webtext, inaugural
from nltk import pos_tag
from collections import defaultdict
from typing import Dict, List, Tuple, Optional, Set
from dataclasses import dataclass
from enum import Enum
import re


class SemanticValidity(Enum):
    """Semantic validity levels based on corpus evidence."""
    INVALID = 0      # No occurrences - red
    RARE = 1         # 1 occurrence - yellow
    POSSIBLE = 2     # 2-5 occurrences - green
    COMMON = 3       # 6-10 occurrences - blue (confident)
    VERY_COMMON = 4  # 11+ occurrences - dark blue (very confident)


@dataclass
class CollocationResult:
    """Result of a collocation analysis."""
    word1: str
    word2: str
    count: int
    validity: SemanticValidity
    examples: List[str]  # Example sentences from corpus


class SemanticAnalyzer:
    """
    Semantic analyzer for word collocations using NLTK.
    
    Analyzes Brown corpus data to determine if word combinations
    (adjective+noun, verb+noun) are semantically valid.
    """
    
    def __init__(self):
        """Initialize the semantic analyzer with NLTK data."""
        self._initialize_vocabulary()
        self._corpus_loaded = False
        
        # Storage for corpus-based collocations
        self.adj_noun_counts = defaultdict(lambda: defaultdict(int))
        self.verb_obj_counts = defaultdict(lambda: defaultdict(int))
        self.noun_adj_counts = defaultdict(lambda: defaultdict(int))
        self.examples_store = defaultdict(list)
        
        # Load corpus data
        self._load_brown_corpus()
    
    def _initialize_vocabulary(self):
        """Initialize lists of 100 nouns, 100 adjectives, and verbs with Polish translations."""
        
        # ==========================================
        # 100 NOUNS (English with Polish translations)
        # ==========================================
        self.nouns = {
            # People
            "child": "dziecko", "man": "mężczyzna", "woman": "kobieta",
            "person": "osoba", "friend": "przyjaciel", "teacher": "nauczyciel",
            "student": "student", "doctor": "lekarz", "mother": "matka",
            "father": "ojciec", "brother": "brat", "sister": "siostra",
            "baby": "niemowlę", "king": "król", "queen": "królowa",
            "soldier": "żołnierz", "artist": "artysta", "writer": "pisarz",
            "worker": "pracownik", "driver": "kierowca",
            
            # Animals
            "dog": "pies", "cat": "kot", "bird": "ptak", "fish": "ryba",
            "horse": "koń", "lion": "lew", "tiger": "tygrys", "bear": "niedźwiedź",
            "wolf": "wilk", "mouse": "mysz", "elephant": "słoń", "monkey": "małpa",
            "snake": "wąż", "rabbit": "królik", "cow": "krowa", "pig": "świnia",
            "sheep": "owca", "chicken": "kurczak", "duck": "kaczka", "eagle": "orzeł",
            
            # Nature
            "tree": "drzewo", "flower": "kwiat", "grass": "trawa", "forest": "las",
            "river": "rzeka", "mountain": "góra", "sea": "morze", "ocean": "ocean",
            "lake": "jezioro", "island": "wyspa", "sun": "słońce", "moon": "księżyc",
            "star": "gwiazda", "sky": "niebo", "cloud": "chmura", "rain": "deszcz",
            "snow": "śnieg", "wind": "wiatr", "fire": "ogień", "water": "woda",
            
            # Objects
            "book": "książka", "table": "stół", "chair": "krzesło", "door": "drzwi",
            "window": "okno", "house": "dom", "car": "samochód", "phone": "telefon",
            "computer": "komputer", "bed": "łóżko", "lamp": "lampa", "clock": "zegar",
            "key": "klucz", "bag": "torba", "box": "pudełko", "bottle": "butelka",
            "cup": "filiżanka", "plate": "talerz", "knife": "nóż", "spoon": "łyżka",
            
            # Abstract / Concepts
            "idea": "pomysł", "problem": "problem", "answer": "odpowiedź",
            "question": "pytanie", "story": "historia", "truth": "prawda",
            "love": "miłość", "fear": "strach", "hope": "nadzieja", "dream": "marzenie",
            "time": "czas", "money": "pieniądze", "work": "praca", "life": "życie",
            "death": "śmierć", "war": "wojna", "peace": "pokój", "power": "moc",
            "music": "muzyka", "art": "sztuka"
        }
        
        # ==========================================
        # 100 ADJECTIVES (English with Polish translations)
        # ==========================================
        self.adjectives = {
            # Size
            "big": "duży", "small": "mały", "large": "wielki", "tiny": "malutki",
            "huge": "ogromny", "tall": "wysoki", "short": "krótki", "long": "długi",
            "wide": "szeroki", "narrow": "wąski",
            
            # Color
            "red": "czerwony", "blue": "niebieski", "green": "zielony",
            "yellow": "żółty", "black": "czarny", "white": "biały",
            "brown": "brązowy", "gray": "szary", "pink": "różowy", "orange": "pomarańczowy",
            
            # Quality
            "good": "dobry", "bad": "zły", "beautiful": "piękny", "ugly": "brzydki",
            "nice": "miły", "great": "świetny", "wonderful": "wspaniały",
            "terrible": "straszny", "perfect": "idealny", "excellent": "doskonały",
            
            # Physical properties
            "hot": "gorący", "cold": "zimny", "warm": "ciepły", "cool": "chłodny",
            "hard": "twardy", "soft": "miękki", "heavy": "ciężki", "light": "lekki",
            "wet": "mokry", "dry": "suchy", "clean": "czysty", "dirty": "brudny",
            
            # Age / Time
            "old": "stary", "young": "młody", "new": "nowy", "ancient": "starożytny",
            "modern": "nowoczesny", "fresh": "świeży", "early": "wczesny", "late": "późny",
            
            # Emotion / Character
            "happy": "szczęśliwy", "sad": "smutny", "angry": "zły", "calm": "spokojny",
            "brave": "odważny", "afraid": "przestraszony", "kind": "miły", "cruel": "okrutny",
            "smart": "mądry", "stupid": "głupi", "clever": "sprytny", "wise": "mądry",
            "honest": "uczciwy", "lazy": "leniwy", "busy": "zajęty", "tired": "zmęczony",
            
            # Other
            "fast": "szybki", "slow": "wolny", "strong": "silny", "weak": "słaby",
            "rich": "bogaty", "poor": "biedny", "full": "pełny", "empty": "pusty",
            "deep": "głęboki", "shallow": "płytki", "thick": "gruby", "thin": "cienki",
            "dark": "ciemny", "bright": "jasny", "loud": "głośny", "quiet": "cichy",
            "sweet": "słodki", "bitter": "gorzki", "sour": "kwaśny", "salty": "słony",
            "famous": "sławny", "strange": "dziwny", "simple": "prosty", "complex": "złożony",
            "important": "ważny", "special": "specjalny", "natural": "naturalny", "real": "prawdziwy"
        }
        
        # ==========================================
        # TRANSITIVE VERBS (English with Polish translations)
        # ==========================================
        self.transitive_verbs = {
            # Common actions
            "eat": "jeść", "drink": "pić", "read": "czytać", "write": "pisać",
            "see": "widzieć", "hear": "słyszeć", "watch": "oglądać", "find": "znaleźć",
            "take": "brać", "give": "dawać", "make": "robić", "build": "budować",
            "buy": "kupować", "sell": "sprzedawać", "open": "otwierać", "close": "zamykać",
            "start": "zaczynać", "finish": "kończyć", "use": "używać", "need": "potrzebować",
            
            # Movement
            "carry": "nieść", "bring": "przynosić", "send": "wysyłać", "throw": "rzucać",
            "catch": "łapać", "push": "pchać", "pull": "ciągnąć", "lift": "podnosić",
            "drop": "upuszczać", "hold": "trzymać",
            
            # Mental actions
            "know": "znać", "understand": "rozumieć", "believe": "wierzyć",
            "remember": "pamiętać", "forget": "zapominać", "think": "myśleć",
            "learn": "uczyć się", "teach": "uczyć", "study": "studiować", "explain": "wyjaśniać",
            
            # Communication
            "tell": "mówić", "ask": "pytać", "answer": "odpowiadać", "call": "dzwonić",
            "meet": "spotykać", "help": "pomagać", "support": "wspierać", "follow": "śledzić",
            
            # Creation / Destruction
            "create": "tworzyć", "destroy": "niszczyć", "break": "łamać", "fix": "naprawiać",
            "cut": "ciąć", "draw": "rysować", "paint": "malować", "design": "projektować",
            
            # Other
            "love": "kochać", "hate": "nienawidzić", "want": "chcieć", "like": "lubić",
            "choose": "wybierać", "accept": "akceptować", "reject": "odrzucać",
            "include": "zawierać", "change": "zmieniać", "control": "kontrolować",
            "play": "grać", "sing": "śpiewać", "enjoy": "cieszyć się", "visit": "odwiedzać",
            "kill": "zabijać", "save": "ratować", "protect": "chronić", "attack": "atakować"
        }
    
    def _load_brown_corpus(self):
        """Load and process multiple NLTK corpora for collocation data."""
        print("Ładowanie korpusów NLTK (Brown, Gutenberg, Inaugural, Webtext)...")
        print("To może potrwać ~1-2 minuty...")
        
        try:
            from nltk.tokenize import sent_tokenize, word_tokenize
            
            # Collect tagged sentences from multiple corpora
            all_tagged_sents = []
            
            # Brown corpus (~1M words, general American English) - already tagged
            print("  Brown corpus...", end=" ", flush=True)
            brown_sents = list(brown.tagged_sents(tagset='universal'))
            all_tagged_sents.extend(brown_sents)
            print(f"({len(brown_sents)} sentences)")
            
            # Gutenberg corpus (classic literature) - ALL files, ALL sentences
            print("  Gutenberg corpus...", end=" ", flush=True)
            gutenberg_count = 0
            for fileid in gutenberg.fileids():  # ALL files
                try:
                    raw_text = gutenberg.raw(fileid)
                    sentences = sent_tokenize(raw_text)
                    for sent_text in sentences:  # ALL sentences
                        words = word_tokenize(sent_text)
                        if 3 < len(words) < 50:
                            tagged = nltk.pos_tag(words, tagset='universal')
                            all_tagged_sents.append(tagged)
                            gutenberg_count += 1
                except Exception as e:
                    pass
            print(f"({gutenberg_count} sentences)")
            
            # Inaugural speeches corpus - ALL sentences
            print("  Inaugural corpus...", end=" ", flush=True)
            inaugural_count = 0
            for fileid in inaugural.fileids():
                try:
                    raw_text = inaugural.raw(fileid)
                    sentences = sent_tokenize(raw_text)
                    for sent_text in sentences:
                        words = word_tokenize(sent_text)
                        if 3 < len(words) < 50:
                            tagged = nltk.pos_tag(words, tagset='universal')
                            all_tagged_sents.append(tagged)
                            inaugural_count += 1
                except:
                    pass
            print(f"({inaugural_count} sentences)")
            
            # Webtext corpus (web forums, chat) - ALL sentences
            print("  Webtext corpus...", end=" ", flush=True)
            webtext_count = 0
            for fileid in webtext.fileids():
                try:
                    raw_text = webtext.raw(fileid)
                    sentences = sent_tokenize(raw_text)
                    for sent_text in sentences:  # ALL sentences
                        words = word_tokenize(sent_text)
                        if 3 < len(words) < 50:
                            tagged = nltk.pos_tag(words, tagset='universal')
                            all_tagged_sents.append(tagged)
                            webtext_count += 1
                except:
                    pass
            print(f"({webtext_count} sentences)")
            
            print(f"\nProcessing {len(all_tagged_sents)} sentences...")
            
            # Process sentences to find ALL collocations (not filtered by vocabulary)
            for sent in all_tagged_sents:
                words_tags = [(w.lower(), t) for w, t in sent]
                
                # Build sentence string for examples
                sentence_str = " ".join(w for w, _ in sent)
                
                # Find adjective-noun pairs - collect ALL, not just our vocabulary
                for i in range(len(words_tags) - 1):
                    word1, tag1 = words_tags[i]
                    word2, tag2 = words_tags[i + 1]
                    
                    # Adjective + Noun pattern - collect ALL pairs
                    if tag1 == 'ADJ' and tag2 == 'NOUN':
                        # Only store if word is alphanumeric
                        if word1.isalpha() and word2.isalpha():
                            self.adj_noun_counts[word1][word2] += 1
                            self.noun_adj_counts[word2][word1] += 1
                            key = f"adj_noun:{word1}:{word2}"
                            if len(self.examples_store[key]) < 3:
                                self.examples_store[key].append(sentence_str[:100])
                    
                    # Verb + Noun pattern - collect ALL pairs
                    if tag1 == 'VERB' and tag2 == 'NOUN':
                        if word1.isalpha() and word2.isalpha():
                            self.verb_obj_counts[word1][word2] += 1
                            key = f"verb_obj:{word1}:{word2}"
                            if len(self.examples_store[key]) < 3:
                                self.examples_store[key].append(sentence_str[:100])
                
                # Also check for verb ... noun patterns (with determiner in between)
                for i in range(len(words_tags) - 2):
                    word1, tag1 = words_tags[i]
                    word2, tag2 = words_tags[i + 1]
                    word3, tag3 = words_tags[i + 2]
                    
                    # Verb + DET + Noun pattern
                    if tag1 == 'VERB' and tag2 == 'DET' and tag3 == 'NOUN':
                        if word1.isalpha() and word3.isalpha():
                            self.verb_obj_counts[word1][word3] += 1
                            key = f"verb_obj:{word1}:{word3}"
                            if len(self.examples_store[key]) < 3:
                                self.examples_store[key].append(sentence_str[:100])
                    
                    # Verb + ADJ + Noun pattern
                    if tag1 == 'VERB' and tag2 == 'ADJ' and tag3 == 'NOUN':
                        if word1.isalpha() and word3.isalpha():
                            self.verb_obj_counts[word1][word3] += 1
            
            self._corpus_loaded = True
            
            # Print statistics
            adj_noun_total = sum(sum(n.values()) for n in self.adj_noun_counts.values())
            verb_obj_total = sum(sum(n.values()) for n in self.verb_obj_counts.values())
            unique_adj_noun = sum(len(n) for n in self.adj_noun_counts.values())
            unique_verb_obj = sum(len(n) for n in self.verb_obj_counts.values())
            
            # Calculate distribution of pair counts
            all_adj_counts = [count for adj_dict in self.adj_noun_counts.values() for count in adj_dict.values()]
            all_verb_counts = [count for verb_dict in self.verb_obj_counts.values() for count in verb_dict.values()]
            
            # Count how many pairs have 1, 2, 3-5, 6-10, 11+ occurrences
            def count_distribution(counts):
                dist = {"1": 0, "2": 0, "3-5": 0, "6-10": 0, "11+": 0}
                for c in counts:
                    if c == 1: dist["1"] += 1
                    elif c == 2: dist["2"] += 1
                    elif 3 <= c <= 5: dist["3-5"] += 1
                    elif 6 <= c <= 10: dist["6-10"] += 1
                    else: dist["11+"] += 1
                return dist
            
            adj_dist = count_distribution(all_adj_counts)
            verb_dist = count_distribution(all_verb_counts)
            
            print(f"Corpus loaded!")
            print(f"   Adjective+Noun: {adj_noun_total} occurrences, {unique_adj_noun} unique pairs")
            print(f"      Distribution: 1x={adj_dist['1']}, 2x={adj_dist['2']}, 3-5x={adj_dist['3-5']}, 6-10x={adj_dist['6-10']}, 11+x={adj_dist['11+']}")
            print(f"   Verb+Object: {verb_obj_total} occurrences, {unique_verb_obj} unique pairs")
            print(f"      Distribution: 1x={verb_dist['1']}, 2x={verb_dist['2']}, 3-5x={verb_dist['3-5']}, 6-10x={verb_dist['6-10']}, 11+x={verb_dist['11+']}")
            
        except Exception as e:
            print(f"Error loading corpus: {e}")
            self._generate_fallback_data()
    
    def _generate_fallback_data(self):
        """Generate fallback data if corpus loading fails."""
        print("Generowanie danych zastępczych...")
        
        # Common collocations as fallback
        common_adj_noun = [
            ("big", "house"), ("small", "child"), ("old", "man"), ("young", "woman"),
            ("good", "idea"), ("bad", "news"), ("hot", "water"), ("cold", "weather"),
            ("long", "time"), ("short", "story"), ("new", "car"), ("old", "friend"),
            ("beautiful", "flower"), ("dark", "night"), ("bright", "light"),
            ("strong", "wind"), ("heavy", "rain"), ("deep", "water"),
            ("white", "snow"), ("black", "cat"), ("red", "rose"), ("blue", "sky"),
            ("great", "power"), ("important", "question"), ("simple", "answer")
        ]
        
        common_verb_obj = [
            ("eat", "food"), ("drink", "water"), ("read", "book"), ("write", "letter"),
            ("watch", "movie"), ("play", "game"), ("make", "money"), ("take", "time"),
            ("find", "answer"), ("open", "door"), ("close", "window"), ("buy", "car"),
            ("love", "music"), ("hate", "war"), ("need", "help"), ("want", "peace"),
            ("teach", "student"), ("learn", "language"), ("build", "house")
        ]
        
        import random
        for adj, noun in common_adj_noun:
            if adj in self.adjectives and noun in self.nouns:
                count = random.randint(5, 25)
                self.adj_noun_counts[adj][noun] = count
                self.noun_adj_counts[noun][adj] = count
        
        for verb, obj in common_verb_obj:
            if verb in self.transitive_verbs and obj in self.nouns:
                count = random.randint(5, 25)
                self.verb_obj_counts[verb][obj] = count
    
    def _get_validity(self, count: int) -> SemanticValidity:
        """Convert count to validity level."""
        if count == 0:
            return SemanticValidity.INVALID
        elif count == 1:
            return SemanticValidity.RARE
        elif count <= 5:
            return SemanticValidity.POSSIBLE
        elif count <= 10:
            return SemanticValidity.COMMON
        else:
            return SemanticValidity.VERY_COMMON
    
    def analyze_adjective_noun(self, adjective: str, noun: str) -> CollocationResult:
        """
        Analyze if an adjective-noun combination is semantically valid.
        
        Args:
            adjective: The adjective to check
            noun: The noun to check
            
        Returns:
            CollocationResult with validity assessment
        """
        adj_lower = adjective.lower()
        noun_lower = noun.lower()
        
        count = self.adj_noun_counts.get(adj_lower, {}).get(noun_lower, 0)
        validity = self._get_validity(count)
        
        key = f"adj_noun:{adj_lower}:{noun_lower}"
        examples = self.examples_store.get(key, [])
        
        return CollocationResult(
            word1=adjective,
            word2=noun,
            count=count,
            validity=validity,
            examples=examples
        )
    
    def analyze_verb_object(self, verb: str, obj: str) -> CollocationResult:
        """
        Analyze if a verb-object combination is semantically valid.
        
        Args:
            verb: The transitive verb to check
            obj: The object noun to check
            
        Returns:
            CollocationResult with validity assessment
        """
        verb_lower = verb.lower()
        obj_lower = obj.lower()
        
        count = self.verb_obj_counts.get(verb_lower, {}).get(obj_lower, 0)
        validity = self._get_validity(count)
        
        key = f"verb_obj:{verb_lower}:{obj_lower}"
        examples = self.examples_store.get(key, [])
        
        return CollocationResult(
            word1=verb,
            word2=obj,
            count=count,
            validity=validity,
            examples=examples
        )
    
    def get_adjective_nouns(self, adjective: str) -> List[Tuple[str, int]]:
        """Get nouns commonly used with this adjective."""
        adj_lower = adjective.lower()
        nouns = self.adj_noun_counts.get(adj_lower, {})
        return sorted(nouns.items(), key=lambda x: x[1], reverse=True)
    
    def get_noun_adjectives(self, noun: str) -> List[Tuple[str, int]]:
        """Get adjectives commonly used with this noun."""
        noun_lower = noun.lower()
        adjs = self.noun_adj_counts.get(noun_lower, {})
        return sorted(adjs.items(), key=lambda x: x[1], reverse=True)
    
    def get_verb_objects(self, verb: str) -> List[Tuple[str, int]]:
        """Get objects commonly used with this verb."""
        verb_lower = verb.lower()
        objs = self.verb_obj_counts.get(verb_lower, {})
        return sorted(objs.items(), key=lambda x: x[1], reverse=True)
    
    def get_wordnet_info(self, word: str) -> Dict:
        """Get WordNet information about a word."""
        synsets = wn.synsets(word)
        
        if not synsets:
            return {"found": False}
        
        synset = synsets[0]
        
        return {
            "found": True,
            "definition": synset.definition(),
            "examples": synset.examples()[:2],
            "synonyms": [lemma.name() for lemma in synset.lemmas()][:5],
            "hypernyms": [h.name().split('.')[0] for h in synset.hypernyms()][:3]
        }
    
    def load_corpus_data(self, path: str) -> bool:
        """Compatibility method - corpus is loaded from NLTK."""
        return self._corpus_loaded
    
    def generate_sample_data(self):
        """Compatibility method - data is loaded from Brown corpus."""
        if not self._corpus_loaded:
            self._generate_fallback_data()


# ============================================================
# MAIN (for testing)
# ============================================================

if __name__ == "__main__":
    analyzer = SemanticAnalyzer()
    
    # Test some collocations
    print("\n--- Test: Przymiotnik + Rzeczownik ---")
    result = analyzer.analyze_adjective_noun("big", "house")
    print(f"'{result.word1} {result.word2}': {result.count} wystąpień, {result.validity.name}")
    
    result = analyzer.analyze_adjective_noun("purple", "elephant")
    print(f"'{result.word1} {result.word2}': {result.count} wystąpień, {result.validity.name}")
    
    print("\n--- Test: Czasownik + Dopełnienie ---")
    result = analyzer.analyze_verb_object("read", "book")
    print(f"'{result.word1} {result.word2}': {result.count} wystąpień, {result.validity.name}")
    
    print("\n--- Częste przymiotniki z 'man': ---")
    for adj, count in analyzer.get_noun_adjectives("man")[:5]:
        print(f"  {adj} man: {count}")
