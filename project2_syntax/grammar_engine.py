"""
Project 2: English SVO Sentence Generator - Grammar Engine
==========================================================
This module provides the grammatical engine for generating English sentences
following the Subject-Verb-Object (SVO) pattern with proper inflection.

Features:
- 100 nouns with irregular plural forms
- 100 adjectives
- 100 verbs with irregular past tense forms
- Proper pronoun and determiner handling
- Support for all major tenses and sentence types
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
from enum import Enum


class Number(Enum):
    SINGULAR = "sg"
    PLURAL = "pl"


class Person(Enum):
    FIRST = "1"
    SECOND = "2"
    THIRD = "3"


class Gender(Enum):
    MALE = "male"
    FEMALE = "female"
    NEUTRAL = "neutral"


class SentenceType(Enum):
    AFFIRMATIVE = "affirmative"
    NEGATIVE = "negative"
    INTERROGATIVE = "interrogative"
    IMPERATIVE = "imperative"
    CONDITIONAL = "conditional"


class Tense(Enum):
    PRESENT_SIMPLE = "Present Simple"
    PAST_SIMPLE = "Past Simple"
    FUTURE_SIMPLE = "Future Simple"
    PRESENT_CONTINUOUS = "Present Continuous"
    PAST_CONTINUOUS = "Past Continuous"
    PRESENT_PERFECT = "Present Perfect"
    MODAL_CAN = "Modal (Can)"
    MODAL_MUST = "Modal (Must)"
    MODAL_SHOULD = "Modal (Should)"


class DeterminerType(Enum):
    NONE = "none"
    DEFINITE = "definite"  # the
    INDEFINITE = "indefinite"  # a/an
    POSSESSIVE = "possessive"  # my, your, his, her, its, our, their
    DEMONSTRATIVE_NEAR = "demonstrative_near"  # this, these
    DEMONSTRATIVE_FAR = "demonstrative_far"  # that, those


@dataclass
class NounPhraseData:
    """Data structure for noun phrase configuration."""
    phrase_type: str  # 'noun' or 'pronoun'
    word: str
    number: Number
    person: Person
    gender: Gender
    determiner_type: DeterminerType
    has_adjective: bool
    adjective: str
    possessive_person: str = "1sg"  # For possessive determiners


@dataclass
class VerbPhraseData:
    """Data structure for verb phrase configuration."""
    word: str
    tense: Tense
    sentence_type: SentenceType


class EnglishGrammarEngine:
    """
    English grammar engine for SVO sentence generation.
    
    Handles inflection, agreement, and sentence construction
    for learning English grammar.
    """
    
    def __init__(self):
        self._initialize_vocabulary()
        self._initialize_grammar_tables()
    
    def _initialize_vocabulary(self):
        """Initialize lists of 100 nouns, adjectives, and verbs."""
        
        # ==========================================
        # 100 NOUNS (organized by category)
        # ==========================================
        self.nouns = [
            # People (20)
            "student", "teacher", "doctor", "driver", "child", "man", "woman", 
            "friend", "family", "king", "queen", "neighbor", "guest", "boss", 
            "worker", "player", "singer", "actor", "judge", "pilot",
            # Animals (20)
            "cat", "dog", "bird", "fish", "horse", "lion", "tiger", "bear", 
            "mouse", "snake", "cow", "pig", "chicken", "duck", "sheep", "wolf", 
            "monkey", "elephant", "rabbit", "spider",
            # Objects (20)
            "table", "chair", "bed", "door", "window", "computer", "phone", 
            "book", "pen", "cup", "plate", "knife", "spoon", "fork", "lamp", 
            "clock", "camera", "bag", "key", "box",
            # Clothing & Accessories (10)
            "picture", "mirror", "shoe", "shirt", "hat", "coat", "dress", 
            "ring", "watch", "glasses",
            # Nature (10)
            "tree", "flower", "river", "mountain", "sea", "ocean", "sun", 
            "moon", "star", "cloud",
            # Weather & Elements (5)
            "rain", "snow", "wind", "fire", "forest",
            # Places (10)
            "beach", "city", "village", "house", "school", "park", "street", 
            "road", "shop", "bank",
            # Buildings & Rooms (5)
            "hospital", "garden", "office", "room", "kitchen",
            # Abstract (10)
            "idea", "problem", "question", "answer", "story", "game", "music", 
            "movie", "dream", "voice"
        ]
        
        # ==========================================
        # 100 ADJECTIVES (organized by category)
        # ==========================================
        self.adjectives = [
            # Size & Shape (20)
            "big", "small", "tall", "short", "long", "wide", "narrow", "fat", 
            "thin", "huge", "tiny", "round", "square", "flat", "deep", "high", 
            "low", "straight", "curved", "thick",
            # Quality & Character (20)
            "good", "bad", "great", "terrible", "beautiful", "ugly", "clean", 
            "dirty", "nice", "mean", "smart", "stupid", "funny", "boring", 
            "interesting", "easy", "difficult", "rich", "poor", "cheap",
            # Value & Status (10)
            "expensive", "safe", "dangerous", "famous", "quiet", "loud", 
            "perfect", "wrong", "right", "important",
            # Temperature & Touch (10)
            "hot", "cold", "warm", "cool", "dry", "wet", "hard", "soft", 
            "heavy", "light",
            # Physical State (10)
            "strong", "weak", "fast", "slow", "old", "new", "young", "tired", 
            "hungry", "thirsty",
            # Health & Life (10)
            "sick", "healthy", "alive", "dead", "open", "closed", "full", 
            "empty", "busy", "free",
            # Colors (10)
            "red", "blue", "green", "yellow", "black", "white", "gray", 
            "brown", "pink", "purple",
            # Appearance (10)
            "orange", "dark", "bright", "shiny", "pale", "colorful", "clear", 
            "blond", "sharp", "smooth",
            # Emotions (10)
            "happy", "sad", "angry", "calm", "excited", "scared", "nervous", 
            "brave", "proud", "shy"
        ]
        
        # ==========================================
        # 100 VERBS (base form)
        # ==========================================
        self.verbs = [
            # Basic Actions (20)
            "eat", "drink", "sleep", "run", "walk", "read", "write", "speak", 
            "listen", "play", "work", "study", "drive", "fly", "swim", "cook", 
            "clean", "wash", "buy", "sell",
            # Transactions & Movement (20)
            "pay", "give", "take", "get", "make", "do", "go", "come", "leave", 
            "stay", "stop", "start", "begin", "finish", "open", "close", "live", 
            "die", "kill", "save",
            # Interpersonal (10)
            "help", "hurt", "love", "hate", "like", "kiss", "hug", "see", 
            "watch", "look",
            # Senses & Cognition (20)
            "hear", "touch", "feel", "smell", "taste", "think", "know", 
            "understand", "believe", "remember", "forget", "want", "need", 
            "try", "use", "find", "lose", "break", "fix", "build",
            # Creative & Expressive (10)
            "cut", "draw", "paint", "sing", "dance", "laugh", "cry", "smile", 
            "shout", "call",
            # Communication (10)
            "ask", "answer", "tell", "say", "show", "hide", "meet", "wait", 
            "move", "change",
            # Learning & Development (10)
            "learn", "teach", "grow", "send", "receive", "sit", "stand", "lie", 
            "win", "wear"
        ]
        
        # ==========================================
        # IRREGULAR VERB FORMS
        # ==========================================
        self.irregular_past = {
            "eat": "ate", "drink": "drank", "sleep": "slept", "run": "ran",
            "read": "read", "write": "wrote", "speak": "spoke", "drive": "drove",
            "fly": "flew", "swim": "swam", "buy": "bought", "sell": "sold",
            "pay": "paid", "give": "gave", "take": "took", "get": "got",
            "make": "made", "do": "did", "go": "went", "come": "came",
            "leave": "left", "begin": "began", "know": "knew", "think": "thought",
            "see": "saw", "hear": "heard", "feel": "felt", "find": "found",
            "lose": "lost", "break": "broke", "cut": "cut", "sing": "sang",
            "tell": "told", "say": "said", "meet": "met", "send": "sent",
            "sit": "sat", "stand": "stood", "win": "won", "wear": "wore",
            "understand": "understood", "teach": "taught", "forget": "forgot",
            "grow": "grew", "hide": "hid", "build": "built", "hurt": "hurt",
            "keep": "kept", "draw": "drew", "lie": "lay", "have": "had"
        }
        
        self.irregular_past_participle = {
            "eat": "eaten", "drink": "drunk", "sleep": "slept", "run": "run",
            "read": "read", "write": "written", "speak": "spoken", "drive": "driven",
            "fly": "flown", "swim": "swum", "buy": "bought", "sell": "sold",
            "pay": "paid", "give": "given", "take": "taken", "get": "got/gotten",
            "make": "made", "do": "done", "go": "gone", "come": "come",
            "leave": "left", "begin": "begun", "know": "known", "think": "thought",
            "see": "seen", "hear": "heard", "feel": "felt", "find": "found",
            "lose": "lost", "break": "broken", "cut": "cut", "sing": "sung",
            "tell": "told", "say": "said", "meet": "met", "send": "sent",
            "sit": "sat", "stand": "stood", "win": "won", "wear": "worn",
            "understand": "understood", "teach": "taught", "forget": "forgotten",
            "grow": "grown", "hide": "hidden", "build": "built", "hurt": "hurt"
        }
        
        # ==========================================
        # IRREGULAR PLURAL NOUNS
        # ==========================================
        self.irregular_plurals = {
            "child": "children", "man": "men", "woman": "women",
            "mouse": "mice", "foot": "feet", "tooth": "teeth",
            "fish": "fish", "sheep": "sheep", "person": "people",
            "knife": "knives", "wife": "wives", "life": "lives",
            "leaf": "leaves", "wolf": "wolves"
        }
    
    def _initialize_grammar_tables(self):
        """Initialize pronoun and determiner tables."""
        
        # Subject pronouns
        self.subject_pronouns = {
            "1sg": "I", "2sg": "you", "3sg_male": "he", "3sg_female": "she",
            "3sg_neutral": "it", "1pl": "we", "2pl": "you", "3pl": "they"
        }
        
        # Object pronouns
        self.object_pronouns = {
            "1sg": "me", "2sg": "you", "3sg_male": "him", "3sg_female": "her",
            "3sg_neutral": "it", "1pl": "us", "2pl": "you", "3pl": "them"
        }
        
        # Possessive determiners
        self.possessive_determiners = {
            "1sg": "my", "2sg": "your", "3sg_male": "his", "3sg_female": "her",
            "3sg_neutral": "its", "1pl": "our", "2pl": "your", "3pl": "their"
        }
        
        # Reflexive pronouns
        self.reflexive_pronouns = {
            "1sg": "myself", "2sg": "yourself", "3sg_male": "himself",
            "3sg_female": "herself", "3sg_neutral": "itself",
            "1pl": "ourselves", "2pl": "yourselves", "3pl": "themselves"
        }
    
    def get_plural(self, noun: str) -> str:
        """Get the plural form of a noun."""
        if noun in self.irregular_plurals:
            return self.irregular_plurals[noun]
        
        # Regular plural rules
        if noun.endswith('y') and noun[-2] not in "aeiou":
            return noun[:-1] + "ies"
        elif noun.endswith(('s', 'x', 'z', 'ch', 'sh')):
            return noun + "es"
        elif noun.endswith('f'):
            return noun[:-1] + "ves"
        elif noun.endswith('fe'):
            return noun[:-2] + "ves"
        else:
            return noun + "s"
    
    def get_past_tense(self, verb: str) -> str:
        """Get the past tense form of a verb."""
        if verb in self.irregular_past:
            return self.irregular_past[verb]
        
        # Regular past tense rules
        if verb.endswith('e'):
            return verb + "d"
        elif verb.endswith('y') and verb[-2] not in "aeiou":
            return verb[:-1] + "ied"
        elif len(verb) >= 3 and verb[-1] not in "wy" and verb[-2] in "aeiou" and verb[-3] not in "aeiou":
            # Double final consonant for CVC pattern
            return verb + verb[-1] + "ed"
        else:
            return verb + "ed"
    
    def get_past_participle(self, verb: str) -> str:
        """Get the past participle form of a verb."""
        if verb in self.irregular_past_participle:
            return self.irregular_past_participle[verb]
        
        # For regular verbs, past participle = past tense
        return self.get_past_tense(verb)
    
    def get_present_participle(self, verb: str) -> str:
        """Get the present participle (gerund) form of a verb."""
        if verb.endswith('ie'):
            return verb[:-2] + "ying"
        elif verb.endswith('e') and not verb.endswith('ee'):
            return verb[:-1] + "ing"
        elif len(verb) >= 3 and verb[-1] not in "wxy" and verb[-2] in "aeiou" and verb[-3] not in "aeiou":
            return verb + verb[-1] + "ing"
        else:
            return verb + "ing"
    
    def get_third_person_singular(self, verb: str) -> str:
        """Get the 3rd person singular present form of a verb."""
        if verb == "have":
            return "has"
        elif verb == "be":
            return "is"
        elif verb == "do":
            return "does"
        elif verb == "go":
            return "goes"
        elif verb.endswith(('o', 'ch', 'sh', 'ss', 'x', 'z')):
            return verb + "es"
        elif verb.endswith('y') and verb[-2] not in "aeiou":
            return verb[:-1] + "ies"
        else:
            return verb + "s"
    
    def get_indefinite_article(self, word: str) -> str:
        """Get the appropriate indefinite article (a/an) for a word."""
        vowel_sounds = ['a', 'e', 'i', 'o', 'u']
        # Handle special cases
        special_an = ['hour', 'honest', 'honor', 'heir']
        special_a = ['university', 'uniform', 'united', 'unique', 'European']
        
        word_lower = word.lower()
        
        for special in special_an:
            if word_lower.startswith(special):
                return "an"
        
        for special in special_a:
            if word_lower.startswith(special.lower()):
                return "a"
        
        if word_lower[0] in vowel_sounds:
            return "an"
        return "a"
    
    def build_noun_phrase(self, data: NounPhraseData, role: str = "subject") -> str:
        """
        Build a complete noun phrase.
        
        Args:
            data: NounPhraseData with all phrase configuration
            role: 'subject' or 'object' (affects pronoun case)
        
        Returns:
            The formatted noun phrase string
        """
        parts = []
        
        # Handle pronouns
        if data.phrase_type == "pronoun":
            key = f"{data.person.value}{data.number.value}"
            
            if data.person == Person.THIRD and data.number == Number.SINGULAR:
                key = f"3sg_{data.gender.value}"
            
            if role == "subject":
                return self.subject_pronouns.get(key, "they")
            else:
                return self.object_pronouns.get(key, "them")
        
        # Handle nouns with determiners and adjectives
        
        # 1. Determiner
        if data.determiner_type == DeterminerType.DEFINITE:
            parts.append("the")
        elif data.determiner_type == DeterminerType.INDEFINITE:
            if data.number == Number.SINGULAR:
                # Check first word (adjective or noun)
                first_word = data.adjective if data.has_adjective else data.word
                parts.append(self.get_indefinite_article(first_word))
            # No article for plural indefinite
        elif data.determiner_type == DeterminerType.POSSESSIVE:
            parts.append(self.possessive_determiners.get(data.possessive_person, "my"))
        elif data.determiner_type == DeterminerType.DEMONSTRATIVE_NEAR:
            parts.append("this" if data.number == Number.SINGULAR else "these")
        elif data.determiner_type == DeterminerType.DEMONSTRATIVE_FAR:
            parts.append("that" if data.number == Number.SINGULAR else "those")
        
        # 2. Adjective
        if data.has_adjective and data.adjective:
            parts.append(data.adjective)
        
        # 3. Noun (with number agreement)
        noun = data.word
        if data.number == Number.PLURAL:
            noun = self.get_plural(noun)
        parts.append(noun)
        
        return " ".join(parts)
    
    def build_verb_phrase(self, data: VerbPhraseData, subject_data: NounPhraseData) -> Dict:
        """
        Build a complete verb phrase with proper conjugation.
        
        Args:
            data: VerbPhraseData with verb configuration
            subject_data: NounPhraseData for subject (needed for agreement)
        
        Returns:
            Dictionary with:
                - 'main': The main verb phrase
                - 'aux': Any auxiliary that comes before subject (for questions)
                - 'hide_subject': True for imperatives
        """
        verb = data.word
        tense = data.tense
        sentence_type = data.sentence_type
        
        # Determine if subject is 3rd person singular
        is_3sg = self._is_third_person_singular(subject_data)
        
        result = {
            "main": "",
            "aux": "",
            "hide_subject": False
        }
        
        # IMPERATIVE - special case
        if sentence_type == SentenceType.IMPERATIVE:
            if tense == Tense.PRESENT_SIMPLE:  # Negative imperative
                result["main"] = f"don't {verb}"
            else:
                result["main"] = verb
            result["hide_subject"] = True
            return result
        
        # CONDITIONAL
        if sentence_type == SentenceType.CONDITIONAL:
            result["main"] = f"would {verb}"
            return result
        
        # MODAL VERBS
        if tense in [Tense.MODAL_CAN, Tense.MODAL_MUST, Tense.MODAL_SHOULD]:
            modal = {
                Tense.MODAL_CAN: "can",
                Tense.MODAL_MUST: "must",
                Tense.MODAL_SHOULD: "should"
            }[tense]
            
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = f"{modal} {verb}"
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"{modal} not {verb}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = modal.capitalize()
                result["main"] = verb
            return result
        
        # FUTURE SIMPLE
        if tense == Tense.FUTURE_SIMPLE:
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = f"will {verb}"
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"will not {verb}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = "Will"
                result["main"] = verb
            return result
        
        # PRESENT PERFECT
        if tense == Tense.PRESENT_PERFECT:
            have = "has" if is_3sg else "have"
            past_part = self.get_past_participle(verb)
            
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = f"{have} {past_part}"
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"{have} not {past_part}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = have.capitalize()
                result["main"] = past_part
            return result
        
        # PRESENT CONTINUOUS
        if tense == Tense.PRESENT_CONTINUOUS:
            be = "is" if is_3sg else "am" if self._is_first_singular(subject_data) else "are"
            present_part = self.get_present_participle(verb)
            
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = f"{be} {present_part}"
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"{be} not {present_part}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = be.capitalize()
                result["main"] = present_part
            return result
        
        # PAST CONTINUOUS
        if tense == Tense.PAST_CONTINUOUS:
            was = "was" if (is_3sg or self._is_first_singular(subject_data)) else "were"
            present_part = self.get_present_participle(verb)
            
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = f"{was} {present_part}"
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"{was} not {present_part}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = was.capitalize()
                result["main"] = present_part
            return result
        
        # PAST SIMPLE
        if tense == Tense.PAST_SIMPLE:
            past = self.get_past_tense(verb)
            
            if sentence_type == SentenceType.AFFIRMATIVE:
                result["main"] = past
            elif sentence_type == SentenceType.NEGATIVE:
                result["main"] = f"did not {verb}"
            elif sentence_type == SentenceType.INTERROGATIVE:
                result["aux"] = "Did"
                result["main"] = verb
            return result
        
        # PRESENT SIMPLE (default)
        if sentence_type == SentenceType.AFFIRMATIVE:
            if is_3sg:
                result["main"] = self.get_third_person_singular(verb)
            else:
                result["main"] = verb
        elif sentence_type == SentenceType.NEGATIVE:
            aux = "does not" if is_3sg else "do not"
            result["main"] = f"{aux} {verb}"
        elif sentence_type == SentenceType.INTERROGATIVE:
            result["aux"] = "Does" if is_3sg else "Do"
            result["main"] = verb
        
        return result
    
    def _is_third_person_singular(self, subject_data: NounPhraseData) -> bool:
        """Check if subject is 3rd person singular."""
        if subject_data.phrase_type == "noun":
            return subject_data.number == Number.SINGULAR
        else:  # pronoun
            return (subject_data.person == Person.THIRD and 
                   subject_data.number == Number.SINGULAR)
    
    def _is_first_singular(self, subject_data: NounPhraseData) -> bool:
        """Check if subject is 1st person singular (I)."""
        return (subject_data.phrase_type == "pronoun" and
                subject_data.person == Person.FIRST and
                subject_data.number == Number.SINGULAR)
    
    def build_sentence(self, subject_data: NounPhraseData, 
                       verb_data: VerbPhraseData, 
                       object_data: NounPhraseData) -> str:
        """
        Build a complete SVO sentence.
        
        Args:
            subject_data: Configuration for the subject noun phrase
            verb_data: Configuration for the verb phrase
            object_data: Configuration for the object noun phrase
        
        Returns:
            The complete, properly formatted sentence
        """
        # Build components
        subject = self.build_noun_phrase(subject_data, role="subject")
        obj = self.build_noun_phrase(object_data, role="object")
        verb_result = self.build_verb_phrase(verb_data, subject_data)
        
        # Construct sentence
        parts = []
        
        if verb_result.get("hide_subject"):
            # Imperative - no subject
            if verb_result["aux"]:
                parts.append(verb_result["aux"])
            parts.append(verb_result["main"])
            parts.append(obj)
        elif verb_data.sentence_type == SentenceType.INTERROGATIVE:
            # Question - aux before subject
            parts.append(verb_result["aux"])
            parts.append(subject)
            parts.append(verb_result["main"])
            parts.append(obj)
        else:
            # Normal order
            parts.append(subject)
            parts.append(verb_result["main"])
            parts.append(obj)
        
        # Join and format
        sentence = " ".join(p for p in parts if p)
        
        # Add punctuation
        if verb_data.sentence_type == SentenceType.INTERROGATIVE:
            sentence += "?"
        elif verb_data.sentence_type == SentenceType.IMPERATIVE:
            sentence += "!"
        else:
            sentence += "."
        
        # Capitalize first letter
        sentence = sentence[0].upper() + sentence[1:]
        
        return sentence
    
    def get_vocabulary_summary(self) -> Dict:
        """Return summary of available vocabulary."""
        return {
            "nouns": len(self.nouns),
            "adjectives": len(self.adjectives),
            "verbs": len(self.verbs),
            "irregular_verbs": len(self.irregular_past),
            "irregular_plurals": len(self.irregular_plurals)
        }


# Example usage
if __name__ == "__main__":
    engine = EnglishGrammarEngine()
    
    # Create subject: "The big dog"
    subject = NounPhraseData(
        phrase_type="noun",
        word="dog",
        number=Number.SINGULAR,
        person=Person.THIRD,
        gender=Gender.NEUTRAL,
        determiner_type=DeterminerType.DEFINITE,
        has_adjective=True,
        adjective="big"
    )
    
    # Create verb: "eat" in present simple, affirmative
    verb = VerbPhraseData(
        word="eat",
        tense=Tense.PRESENT_SIMPLE,
        sentence_type=SentenceType.AFFIRMATIVE
    )
    
    # Create object: "the food"
    obj = NounPhraseData(
        phrase_type="noun",
        word="food",
        number=Number.SINGULAR,
        person=Person.THIRD,
        gender=Gender.NEUTRAL,
        determiner_type=DeterminerType.DEFINITE,
        has_adjective=False,
        adjective=""
    )
    
    sentence = engine.build_sentence(subject, verb, obj)
    print(f"Generated sentence: {sentence}")
    
    # Test different sentence types
    for sent_type in SentenceType:
        verb.sentence_type = sent_type
        sentence = engine.build_sentence(subject, verb, obj)
        print(f"{sent_type.value}: {sentence}")
