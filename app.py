import json
import tkinter as tk
from tkinter import ttk, messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from PIL import Image, ImageTk
import os
import sys
import random
import requests
import time
from typing import List, Dict, Optional

class DutchWordAPI:
    def __init__(self):
        # Working LibreTranslate public instances (reordered by reliability)
        self.api_urls = [
            "https://translate.terraprint.co",  # This one works great!
            "https://libretranslate.eowneon.com",
            "https://translate.astian.org", 
            "https://translate.fortytwo-it.com",
            "https://libretranslate.com"  # Moved to last since it's giving 400 errors
        ]
        
        # Comprehensive Dutch word database
        self.common_dutch_words = [
            # Basic nouns
            "huis", "water", "boek", "auto", "kat", "hond", "school", "werk", "eten", "tijd",
            "liefde", "vriend", "familie", "moeder", "vader", "kind", "broer", "zus", "leven", "dood",
            "man", "vrouw", "persoon", "mensen", "dier", "boom", "bloem", "plant", "stad", "land",
            "wereld", "hemel", "aarde", "zon", "maan", "ster", "berg", "zee", "rivier", "meer",
            "park", "straat", "weg", "brug", "gebouw", "kamer", "deur", "raam", "tafel", "stoel",
            "bed", "kast", "keuken", "badkamer", "toilet", "douche", "bad", "spiegel", "lamp", "klok",
            
            # Colors
            "rood", "blauw", "groen", "geel", "oranje", "paars", "roze", "bruin", "grijs", "zwart",
            "wit", "kleur", "licht", "donker",
            
            # Adjectives
            "groot", "klein", "mooi", "lelijk", "nieuw", "oud", "goed", "slecht", "warm", "koud",
            "heet", "koel", "zacht", "hard", "droog", "nat", "schoon", "vuil", "open", "dicht",
            "vol", "leeg", "hoog", "laag", "lang", "kort", "breed", "smal", "dik", "dun",
            "zwaar", "licht", "helder", "rustig", "luid", "stil", "snel", "langzaam", "vroeg", "laat",
            "makkelijk", "moeilijk", "belangrijk", "interessant", "leuk", "saai", "duur", "goedkoop",
            
            # Verbs
            "zijn", "hebben", "gaan", "komen", "zien", "horen", "spreken", "zeggen", "luisteren", "kijken",
            "lopen", "rennen", "zitten", "staan", "liggen", "slapen", "wakker", "eten", "drinken", "koken",
            "werken", "studeren", "leren", "onderwijzen", "spelen", "lachen", "huilen", "denken", "voelen",
            "weten", "begrijpen", "helpen", "maken", "doen", "gebruiken", "kopen", "verkopen", "geven", "nemen",
            
            # Time
            "nu", "toen", "morgen", "gisteren", "vandaag", "week", "maand", "jaar", "dag", "nacht",
            "ochtend", "middag", "avond", "uur", "minuut", "seconde", "moment", "altijd", "nooit", "soms",
            "vaak", "zelden", "vroeger", "later", "binnenkort", "recent",
            
            # Food
            "brood", "kaas", "melk", "vlees", "vis", "groente", "fruit", "appel", "banaan", "sinaasappel",
            "tomaat", "aardappel", "ui", "knoflook", "wortel", "sla", "rijst", "pasta", "pizza", "soep",
            "thee", "koffie", "bier", "wijn", "water", "sap", "suiker", "zout", "peper", "boter",
            
            # Body parts
            "hoofd", "haar", "gezicht", "oog", "oor", "neus", "mond", "tand", "tong", "nek",
            "schouder", "arm", "hand", "vinger", "borst", "buik", "rug", "been", "knie", "voet",
            "teen", "huid", "hart", "bloed", "bot", "spier",
            
            # Clothes
            "kleren", "shirt", "broek", "jurk", "rok", "jas", "mantel", "hoed", "pet", "schoen",
            "sok", "handschoen", "sjaal", "riem", "tas", "portemonnee",
            
            # Weather
            "weer", "zon", "regen", "sneeuw", "wind", "storm", "wolken", "hemel", "temperatuur",
            "warm", "koud", "nat", "droog", "bewolkt", "zonnig", "regenachtig"
        ]
        
        # Enhanced fallback word database with proper articles and sentences
        self.fallback_words = [
            {
                "number": 1,
                "dutch_word": "huis",
                "english_translations": ["house"],
                "particle": "het",
                "dutch_sentence": "Het huis is groot en mooi.",
                "english_sentence": "The house is big and beautiful."
            },
            {
                "number": 2,
                "dutch_word": "water",
                "english_translations": ["water"],
                "particle": "het",
                "dutch_sentence": "Het water is koud vandaag.",
                "english_sentence": "The water is cold today."
            },
            {
                "number": 3,
                "dutch_word": "auto",
                "english_translations": ["car"],
                "particle": "de",
                "dutch_sentence": "De auto rijdt heel snel.",
                "english_sentence": "The car drives very fast."
            },
            {
                "number": 4,
                "dutch_word": "kat",
                "english_translations": ["cat"],
                "particle": "de",
                "dutch_sentence": "De kat slaapt op de bank.",
                "english_sentence": "The cat sleeps on the couch."
            },
            {
                "number": 5,
                "dutch_word": "school",
                "english_translations": ["school"],
                "particle": "de",
                "dutch_sentence": "De school begint om acht uur.",
                "english_sentence": "School starts at eight o'clock."
            },
            {
                "number": 6,
                "dutch_word": "boek",
                "english_translations": ["book"],
                "particle": "het",
                "dutch_sentence": "Dit boek is heel interessant.",
                "english_sentence": "This book is very interesting."
            },
            {
                "number": 7,
                "dutch_word": "werk",
                "english_translations": ["work", "job"],
                "particle": "het",
                "dutch_sentence": "Het werk is heel belangrijk.",
                "english_sentence": "The work is very important."
            },
            {
                "number": 8,
                "dutch_word": "tijd",
                "english_translations": ["time"],
                "particle": "de",
                "dutch_sentence": "De tijd gaat snel voorbij.",
                "english_sentence": "Time goes by quickly."
            },
            {
                "number": 9,
                "dutch_word": "vriend",
                "english_translations": ["friend"],
                "particle": "de",
                "dutch_sentence": "De vriend is heel aardig.",
                "english_sentence": "The friend is very nice."
            },
            {
                "number": 10,
                "dutch_word": "leven",
                "english_translations": ["life"],
                "particle": "het",
                "dutch_sentence": "Het leven is mooi.",
                "english_sentence": "Life is beautiful."
            }
        ]

    def translate_text(self, text: str, source_lang: str = "nl", target_lang: str = "en") -> Optional[str]:
        """Translate text using LibreTranslate API with multiple fallbacks"""
        
        for i, url in enumerate(self.api_urls):
            try:
                print(f"  Trying server {i+1}/{len(self.api_urls)}: {url}")
                
                response = requests.post(
                    f"{url}/translate",
                    json={
                        "q": text,
                        "source": source_lang,
                        "target": target_lang,
                        "format": "text"
                    },
                    headers={"Content-Type": "application/json"},
                    timeout=8
                )
                
                if response.status_code == 200:
                    try:
                        result = response.json()
                        translated_text = result.get("translatedText", "").strip()
                        if translated_text and translated_text.lower() != text.lower():
                            print(f"  ✅ Success: {text} -> {translated_text}")
                            return translated_text
                        else:
                            print(f"  ⚠️ Empty or identical translation from {url}")
                    except json.JSONDecodeError:
                        print(f"  ❌ Invalid JSON response from {url}")
                else:
                    print(f"  ❌ HTTP {response.status_code} from {url}")
                    
            except requests.exceptions.Timeout:
                print(f"  ⏱️ Timeout from {url}")
            except requests.exceptions.ConnectionError:
                print(f"  🔌 Connection error to {url}")
            except Exception as e:
                print(f"  ❌ Error with {url}: {str(e)[:50]}...")
        
        print(f"  📝 All translation servers failed for '{text}'")
        return None

    def get_word_data(self, word: str) -> Optional[Dict]:
        """Get Dutch word data using LibreTranslate API"""
        try:
            # Translate the word
            translation = self.translate_text(word, "nl", "en")
            
            if translation:
                # Create example sentences in Dutch
                dutch_sentences = [
                    f"Ik zie een {word}.",
                    f"Dit is een {word}.",
                    f"De {word} is mooi.",
                    f"Het {word} is belangrijk."
                ]
                
                # Pick a sentence based on the word
                dutch_sentence = random.choice(dutch_sentences)
                
                # Translate the sentence
                english_sentence = self.translate_text(dutch_sentence, "nl", "en")
                if not english_sentence:
                    english_sentence = f"The {translation} is important."
                
                # Determine particle (simplified logic)
                particle = self.determine_particle(word)
                
                result = {
                    "dutch_word": word,
                    "english_translations": [translation],
                    "particle": particle,
                    "dutch_sentence": dutch_sentence,
                    "english_sentence": english_sentence
                }
                
                return result
                
        except Exception as e:
            print(f"Error getting word data for '{word}': {e}")
        
        return None

    def determine_particle(self, word: str) -> str:
        """Determine Dutch article (de/het) for a word"""
        # Common 'het' words (neuter nouns)
        het_words = {
            "huis", "water", "boek", "werk", "leven", "kind", "dier", "eten", "weer", "hoofd",
            "gezicht", "hart", "bloed", "bed", "raam", "toilet", "bad", "park", "gebouw",
            "moment", "gevoel", "idee", "probleem", "resultaat", "project", "systeem",
            "centrum", "museum", "theater", "hotel", "restaurant", "station", "vliegtuig"
        }
        
        # If word ends in common neuter suffixes
        neuter_endings = ["-je", "-tje", "-pje", "-kje", "-isme", "-ment", "-um"]
        
        if word in het_words:
            return "het"
        
        for ending in neuter_endings:
            if word.endswith(ending.replace("-", "")):
                return "het"
        
        # Default to "de" (covers about 75% of Dutch nouns)
        return "de"

    def generate_word_database(self, num_words: int = 500) -> List[Dict]:
        """Generate a database of Dutch words using LibreTranslate"""
        words = []
        used_words = set()
        
        print(f"Generating {num_words} Dutch words using LibreTranslate API...")
        
        # Shuffle word list for variety
        word_list = self.common_dutch_words.copy()
        random.shuffle(word_list)
        
        # Extend list if needed
        while len(word_list) < num_words:
            word_list.extend(self.common_dutch_words)
        
        api_successes = 0
        
        for word in word_list[:num_words * 2]:  # Try more words than needed
            if word in used_words or len(words) >= num_words:
                continue
                
            used_words.add(word)
            
            print(f"Processing {len(words)+1}/{num_words}: {word}")
            
            # Try LibreTranslate API (with better success rate)
            word_data = self.get_word_data(word)
            
            if word_data:
                word_data["number"] = len(words) + 1
                words.append(word_data)
                api_successes += 1
                print(f"  ✅ Translation success")
                time.sleep(1.0)  # Longer delay to be respectful to free APIs
            else:
                # Create enhanced fallback entry
                translation = self.get_basic_translation(word)
                particle = self.determine_particle(word)
                
                word_entry = {
                    "number": len(words) + 1,
                    "dutch_word": word,
                    "english_translations": [translation],
                    "particle": particle,
                    "dutch_sentence": f"{particle.title()} {word} is heel {random.choice(['mooi', 'belangrijk', 'interessant', 'goed'])}.",
                    "english_sentence": f"The {translation} is very {random.choice(['beautiful', 'important', 'interesting', 'good'])}."
                }
                words.append(word_entry)
                print(f"  📝 Enhanced fallback created")
            
            if len(words) >= num_words:
                break
        
        # Fill remaining with fallback words if needed
        while len(words) < num_words:
            fallback_word = random.choice(self.fallback_words)
            fallback_word = fallback_word.copy()
            fallback_word["number"] = len(words) + 1
            words.append(fallback_word)
        
        print(f"\n📊 Generation complete:")
        print(f"  Total words: {len(words)}")
        print(f"  API successes: {api_successes}")
        print(f"  Fallback words: {len(words) - api_successes}")
        
        return words[:num_words]

    def get_basic_translation(self, word: str) -> str:
        """Get basic English translation for common Dutch words"""
        basic_translations = {
            # Basic words
            "huis": "house", "water": "water", "boek": "book", "auto": "car",
            "kat": "cat", "hond": "dog", "school": "school", "werk": "work",
            "eten": "food", "tijd": "time", "liefde": "love", "vriend": "friend",
            "familie": "family", "moeder": "mother", "vader": "father", "kind": "child",
            "broer": "brother", "zus": "sister", "leven": "life", "dood": "death",
            "man": "man", "vrouw": "woman", "persoon": "person", "mensen": "people",
            
            # Colors
            "rood": "red", "blauw": "blue", "groen": "green", "geel": "yellow",
            "wit": "white", "zwart": "black", "oranje": "orange", "paars": "purple",
            "roze": "pink", "bruin": "brown", "grijs": "gray",
            
            # Adjectives
            "groot": "big", "klein": "small", "mooi": "beautiful", "lelijk": "ugly",
            "nieuw": "new", "oud": "old", "goed": "good", "slecht": "bad",
            "warm": "warm", "koud": "cold", "heet": "hot", "droog": "dry", "nat": "wet",
            
            # Time
            "dag": "day", "nacht": "night", "week": "week", "maand": "month", "jaar": "year",
            "vandaag": "today", "morgen": "tomorrow", "gisteren": "yesterday",
            
            # Verbs
            "zijn": "to be", "hebben": "to have", "gaan": "to go", "komen": "to come",
            "zien": "to see", "horen": "to hear", "eten": "to eat", "drinken": "to drink"
        }
        return basic_translations.get(word, word)

def load_words():
    """Load words from LibreTranslate API or JSON cache"""
    api = DutchWordAPI()
    
    # Check for cached words first
    cache_file = os.path.join(os.path.dirname(__file__), 'data', 'dutch_words_cache.json')
    
    if os.path.exists(cache_file):
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cached_words = json.load(f)
            print(f"📚 Loaded {len(cached_words)} words from cache")
            print("💡 Delete data/dutch_words_cache.json to refresh from API")
            return cached_words
        except Exception as e:
            print(f"❌ Error loading cache: {e}")
    
    # Generate new word database using LibreTranslate
    print("🌐 Generating Dutch words using LibreTranslate API...")
    print("⚠️  This may take a while due to API rate limiting...")
    words = api.generate_word_database(100)  # Reduced to 100 words for faster generation
    
    # Save to cache
    os.makedirs(os.path.dirname(cache_file), exist_ok=True)
    try:
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(words, f, ensure_ascii=False, indent=2)
        print(f"💾 Saved {len(words)} words to cache")
    except Exception as e:
        print(f"❌ Error saving cache: {e}")
    
    return words

class FlashcardApp:
    def __init__(self, root, words):
        self.root = root
        self.words = words
        random.shuffle(self.words)
        self.index = 0
        self.card = None
        self.theme = "darkly"
        self.style = tb.Style(self.theme)
        self.flipped = False
        self.flips = 0
        self.checked = False

        # Stats
        self.correct_no_flip = 0
        self.correct_with_flip = 0
        self.skipped_or_wrong = 0

        # Window Setup
        self.root.title("Dutch Flashcard App - LibreTranslate Edition")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        # Theme Toggle
        self.setup_theme_toggle()
        
        # Main UI
        self.setup_main_ui()
        
        # Menu bar
        self.setup_menu()
        
        # Bind keys
        self.root.bind("<Return>", lambda event: self.check_answer())
        self.root.bind("<space>", lambda event: self.flip_card())
        self.root.bind("<Right>", lambda event: self.next_card())
        
        self.load_card()

    def setup_theme_toggle(self):
        self.top_frame = ttk.Frame(self.root)
        self.top_frame.pack(anchor="ne", padx=10, pady=5)

        self.theme_button = ttk.Button(self.top_frame, text="🌙", command=self.toggle_theme, width=3)
        self.theme_button.pack()

    def setup_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Refresh Words", command=self.refresh_words)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_command(label="About", command=self.show_about)

    def setup_main_ui(self):
        # Main frame
        self.main_frame = ttk.Frame(self.root, padding=20)
        self.main_frame.pack(fill="both", expand=True)

        # Counter
        self.counter_label = ttk.Label(self.main_frame, text="", font=("Helvetica", 10))
        self.counter_label.pack(pady=(0, 10))

        # Card frame
        self.card_frame = ttk.LabelFrame(self.main_frame, text="Dutch Flashcard", padding=20)
        self.card_frame.pack(pady=20, ipadx=10, ipady=10, fill="both", expand=True)

        # Word display
        self.particle_word_frame = ttk.Frame(self.card_frame)
        self.particle_word_frame.pack(pady=(10, 5))
        
        self.particle_label = ttk.Label(self.particle_word_frame, text="", font=("Helvetica", 16, "italic"))
        self.particle_label.pack(side="left", padx=(0, 5))
        
        self.word_label = ttk.Label(self.particle_word_frame, text="", font=("Helvetica", 20, "bold"))
        self.word_label.pack(side="left")

        # Sentence display
        self.sentence_label = ttk.Label(self.card_frame, text="", font=("Helvetica", 12), 
                                      wraplength=500, justify="center", foreground="gray")
        self.sentence_label.pack(pady=(10, 20))

        # Input
        self.entry = ttk.Entry(self.card_frame, font=("Helvetica", 14), justify="center")
        self.entry.pack(pady=5)

        # Feedback
        self.feedback_label = ttk.Label(self.card_frame, text="", font=("Helvetica", 12))
        self.feedback_label.pack(pady=(5, 10))

        # Buttons
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack()

        self.flip_button = ttk.Button(self.button_frame, text="Flip (Space)", command=self.flip_card)
        self.flip_button.grid(row=0, column=0, padx=5)

        self.submit_button = ttk.Button(self.button_frame, text="Check (Enter)", command=self.check_answer)
        self.submit_button.grid(row=0, column=1, padx=5)

        self.next_button = ttk.Button(self.button_frame, text="Next (→)", command=self.next_card)
        self.next_button.grid(row=0, column=2, padx=5)

        self.shuffle_button = ttk.Button(self.button_frame, text="Shuffle", command=self.shuffle_cards)
        self.shuffle_button.grid(row=0, column=3, padx=5)

        # Stats
        self.stats_label = ttk.Label(self.main_frame, text="", font=("Helvetica", 12))
        self.stats_label.pack(pady=10)

    def refresh_words(self):
        """Refresh the word database"""
        try:
            cache_file = os.path.join(os.path.dirname(__file__), 'data', 'dutch_words_cache.json')
            if os.path.exists(cache_file):
                os.remove(cache_file)
            
            self.words = load_words()
            random.shuffle(self.words)
            self.index = 0
            self.load_card()
            messagebox.showinfo("Success", f"Refreshed word database with {len(self.words)} words!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh words: {e}")

    def show_instructions(self):
        instructions = """Dutch Flashcard App - LibreTranslate Edition

1. Study the Dutch word and its article (de/het)
2. Type the English translation
3. Press Enter or 'Check' to verify
4. Use 'Flip' or Spacebar to see hints
5. Press → or 'Next' for next card

Scoring:
✅ Perfect (no flip) = Best score
🟨 Good (after flip) = Good score
❌ Wrong/skipped = No points

Features:
- 500+ Dutch words via LibreTranslate API
- Real-time translation
- Proper Dutch articles (de/het)
- Example sentences"""
        
        messagebox.showinfo("Instructions", instructions)

    def show_about(self):
        about_text = f"""Dutch Flashcard App v3.0
LibreTranslate Edition

Powered by LibreTranslate open-source API
Total words: {len(self.words)}

Features:
✅ Free translation API
✅ Dutch-English direct translation
✅ No API key required
✅ Privacy-focused (open source)
✅ Multiple fallback servers

Perfect for learning Dutch! 🇳🇱"""
        
        messagebox.showinfo("About", about_text)

    def toggle_theme(self):
        self.theme = "flatly" if self.theme == "darkly" else "darkly"
        self.style.theme_use(self.theme)
        self.theme_button.config(text="☀️" if self.theme == "darkly" else "🌙")

    def load_card(self):
        self.flipped = False
        self.flips = 0
        self.checked = False
        self.card = self.words[self.index]
        
        # Update display
        self.counter_label.config(text=f"Card {self.index + 1} of {len(self.words)}")
        self.particle_label.config(text=self.card.get("particle", "de"))
        self.word_label.config(text=self.card["dutch_word"])
        self.sentence_label.config(text="")
        self.feedback_label.config(text="")
        self.entry.delete(0, tk.END)
        self.entry.focus()
        self.submit_button.state(["!disabled"])

    def flip_card(self):
        self.flips += 1
        if self.flips == 1:
            translation = self.card["english_translations"]
            front = translation[0] if isinstance(translation, list) else translation
            
            sentence_text = f"Translation: {front}\n\n"
            sentence_text += f"🇳🇱 {self.card['dutch_sentence']}\n"
            sentence_text += f"🇬🇧 {self.card['english_sentence']}"
            
            self.sentence_label.config(text=sentence_text)
            self.flipped = True
            self.root.after(3000, self.auto_flip_back)
        elif self.flips > 1:
            self.feedback_label.config(text="Too many flips! Card skipped.", foreground="red")
            if not self.checked:
                self.skipped_or_wrong += 1
                self.update_stats()
            self.submit_button.state(["disabled"])

    def auto_flip_back(self):
        if self.flipped:
            self.sentence_label.config(text="")
            self.flipped = False

    def check_answer(self):
        if self.checked:
            return

        user_input = self.entry.get().strip().lower()
        translations = self.card["english_translations"]
        if isinstance(translations, str):
            translations = [translations]
        
        correct = any(
            user_input == t.lower() or 
            user_input in t.lower() or 
            t.lower() in user_input
            for t in translations
        )

        if correct:
            if self.flips == 0:
                self.correct_no_flip += 1
                self.feedback_label.config(text="✅ Perfect! No flip needed", foreground="green")
            elif self.flips == 1:
                self.correct_with_flip += 1
                self.feedback_label.config(text="🟨 Correct after seeing hint", foreground="orange")
            else:
                self.feedback_label.config(text="❌ Too many flips", foreground="red")
        else:
            self.skipped_or_wrong += 1
            acceptable = ", ".join(translations)
            self.feedback_label.config(
                text=f"❌ Incorrect. Answer: {acceptable}",
                foreground="red"
            )

        self.checked = True
        self.submit_button.state(["disabled"])
        self.update_stats()

    def next_card(self):
        if not self.checked:
            self.skipped_or_wrong += 1
            self.update_stats()
        self.index = (self.index + 1) % len(self.words)
        self.load_card()

    def update_stats(self):
        total = self.correct_no_flip + self.correct_with_flip + self.skipped_or_wrong
        if total > 0:
            perfect_pct = (self.correct_no_flip / total) * 100
            good_pct = (self.correct_with_flip / total) * 100
            stats_text = f"✅ Perfect: {self.correct_no_flip} ({perfect_pct:.1f}%) | "
            stats_text += f"🟨 Good: {self.correct_with_flip} ({good_pct:.1f}%) | "
            stats_text += f"❌ Wrong/Skipped: {self.skipped_or_wrong}"
        else:
            stats_text = "No cards completed yet"
        
        self.stats_label.config(text=stats_text)

    def shuffle_cards(self):
        random.shuffle(self.words)
        self.index = 0
        self.load_card()

if __name__ == "__main__":
    print("🇳🇱 Dutch Flashcard App - LibreTranslate Edition")
    print("Loading Dutch words using LibreTranslate API...")
    
    # Load words
    words = load_words()
    
    # Create and run app
    root = tb.Window(themename="darkly")
    app = FlashcardApp(root, words)
    root.mainloop()