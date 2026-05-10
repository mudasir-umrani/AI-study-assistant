# ============================================================
#        AI STUDY ASSISTANT - No API Needed!
#        100% Free Python Project for Students
# ============================================================
# HOW TO RUN:
#   1. Make sure Python is installed
#   2. Run this command:  python study_assistant.py
#   No installation needed!
# ============================================================

import random       # For quiz shuffling and random tips
import datetime     # For date and time
import json         # For saving/loading notes
import os           # For file checking
import time         # For study timer

# ─────────────────────────────────────────
#  KNOWLEDGE BASE — All study content here
# ─────────────────────────────────────────

KNOWLEDGE_BASE = {

    "math": {
        "topics": {
            "algebra": """
📘 ALGEBRA BASICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Variable: A letter that represents an unknown number (e.g. x, y)
• Expression: A group of numbers and variables (e.g. 2x + 3)
• Equation: Two expressions that are equal (e.g. 2x + 3 = 7)

🔑 KEY RULES:
  - Addition rule:     x + a = b  →  x = b - a
  - Subtraction rule:  x - a = b  →  x = b + a
  - Multiplication:    ax = b     →  x = b ÷ a
  - Division rule:     x/a = b    →  x = b × a

📌 EXAMPLE:
  Solve: 2x + 4 = 10
  Step 1: 2x = 10 - 4 = 6
  Step 2: x = 6 ÷ 2 = 3
  Answer: x = 3
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "geometry": """
📘 GEOMETRY BASICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📐 SHAPES & FORMULAS:

  SQUARE:
    Area = side × side = s²
    Perimeter = 4 × side

  RECTANGLE:
    Area = length × width
    Perimeter = 2(length + width)

  TRIANGLE:
    Area = ½ × base × height
    Perimeter = a + b + c
    Sum of angles = 180°

  CIRCLE:
    Area = π × r²       (π ≈ 3.14159)
    Circumference = 2πr

  PYTHAGOREAN THEOREM (Right Triangle):
    a² + b² = c²
    (c is the longest side called hypotenuse)

📌 EXAMPLE:
  Rectangle with length=8, width=5
  Area = 8 × 5 = 40 square units
  Perimeter = 2(8+5) = 26 units
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "fractions": """
📘 FRACTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Numerator = top number
• Denominator = bottom number

➕ ADDING:    1/4 + 2/4 = 3/4   (same denominator)
              1/3 + 1/4 = 4/12 + 3/12 = 7/12

✖️ MULTIPLYING: 2/3 × 3/4 = 6/12 = 1/2

➗ DIVIDING:   2/3 ÷ 1/4 = 2/3 × 4/1 = 8/3
               (flip the second fraction, then multiply)

• Simplify by dividing top and bottom by same number
  Example: 6/8 → divide both by 2 → 3/4
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "percentages": """
📘 PERCENTAGES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Percent means "per hundred"
• 50% = 50/100 = 0.5

🔑 FORMULAS:
  Find % of number:   (% ÷ 100) × number
  Find what % is:     (part ÷ whole) × 100
  Increase by %:      number × (1 + %/100)
  Decrease by %:      number × (1 - %/100)

📌 EXAMPLES:
  20% of 80 = (20/100) × 80 = 16
  45 out of 60 as % = (45/60) × 100 = 75%
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "What is 2x + 4 = 12, find x?", "a": "4", "options": ["3", "4", "5", "6"]},
            {"q": "Area of a rectangle with length 6 and width 4?", "a": "24", "options": ["20", "24", "10", "48"]},
            {"q": "What is 25% of 200?", "a": "50", "options": ["25", "40", "50", "75"]},
            {"q": "What is 3/4 + 1/4?", "a": "1", "options": ["1/2", "3/8", "1", "2"]},
            {"q": "In Pythagorean theorem a=3, b=4, what is c?", "a": "5", "options": ["5", "7", "6", "4"]},
        ]
    },

    "physics": {
        "topics": {
            "motion": """
📘 MOTION & SPEED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 KEY FORMULAS:
  Speed    = Distance ÷ Time         (v = d/t)
  Distance = Speed × Time            (d = v×t)
  Time     = Distance ÷ Speed        (t = d/v)

  Acceleration = (Final speed - Initial speed) ÷ Time
               a = (v - u) / t

📌 EXAMPLE:
  Car travels 150 km in 3 hours
  Speed = 150 ÷ 3 = 50 km/h

🔑 NEWTON'S 3 LAWS:
  1. An object stays still or keeps moving unless a force acts on it
  2. Force = Mass × Acceleration  (F = ma)
  3. Every action has an equal and opposite reaction
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "forces": """
📘 FORCES & GRAVITY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Force = push or pull on an object
• Unit of force = Newton (N)

🔑 KEY FORMULAS:
  Weight = Mass × Gravity    (W = mg)
  Gravity on Earth = 9.8 m/s²

  Pressure = Force ÷ Area    (P = F/A)

📌 EXAMPLE:
  Mass of object = 10 kg
  Weight = 10 × 9.8 = 98 N

🔑 TYPES OF FORCES:
  - Gravity (pulls things down)
  - Friction (opposes motion)
  - Normal force (pushes perpendicular to surface)
  - Applied force (human push/pull)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "energy": """
📘 ENERGY & WORK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 TYPES OF ENERGY:
  - Kinetic Energy (KE): energy of motion
    KE = ½ × mass × velocity²

  - Potential Energy (PE): stored energy
    PE = mass × gravity × height
    PE = mgh

  - Thermal, Sound, Light, Chemical, Nuclear

🔑 WORK FORMULA:
  Work = Force × Distance   (W = F × d)
  Unit = Joule (J)

📌 EXAMPLE:
  Push a box with 10N force for 5 meters
  Work = 10 × 5 = 50 Joules
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "Formula for Speed?", "a": "Distance/Time", "options": ["Distance×Time", "Distance/Time", "Time/Distance", "Force×Mass"]},
            {"q": "Newton's 2nd Law formula?", "a": "F=ma", "options": ["F=mv", "F=ma", "F=mg", "F=m/a"]},
            {"q": "Unit of Force?", "a": "Newton", "options": ["Joule", "Watt", "Newton", "Pascal"]},
            {"q": "Gravity on Earth is approximately?", "a": "9.8 m/s²", "options": ["9.8 m/s²", "10 m/s²", "8.9 m/s²", "9 m/s²"]},
            {"q": "KE formula?", "a": "½mv²", "options": ["mv²", "½mv²", "mgh", "Fd"]},
        ]
    },

    "chemistry": {
        "topics": {
            "atoms": """
📘 ATOMS & ELEMENTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Atom = smallest particle of an element
• Made of: Protons (+), Neutrons (0), Electrons (-)
• Protons & Neutrons = in the nucleus (center)
• Electrons = orbit around nucleus

🔑 KEY TERMS:
  Atomic Number = number of protons
  Mass Number   = protons + neutrons
  Element       = substance with one type of atom
  Compound      = two or more elements combined

📌 COMMON ELEMENTS:
  H  = Hydrogen   (atomic no. 1)
  O  = Oxygen     (atomic no. 8)
  C  = Carbon     (atomic no. 6)
  N  = Nitrogen   (atomic no. 7)
  Na = Sodium     (atomic no. 11)
  Fe = Iron       (atomic no. 26)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "reactions": """
📘 CHEMICAL REACTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Reactants → Products
• Law of Conservation: atoms are never created/destroyed

🔑 TYPES OF REACTIONS:
  1. Synthesis:      A + B → AB
  2. Decomposition:  AB → A + B
  3. Combustion:     Fuel + O₂ → CO₂ + H₂O
  4. Acid + Base:    Neutralization → Salt + Water

📌 COMMON FORMULAS:
  Water:          H₂O
  Carbon dioxide: CO₂
  Sodium chloride (salt): NaCl
  Glucose:        C₆H₁₂O₆

🔑 pH SCALE:
  0-6  = Acid (lemon juice, vinegar)
  7    = Neutral (pure water)
  8-14 = Base/Alkali (soap, bleach)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "states": """
📘 STATES OF MATTER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 THREE STATES:
  SOLID   → fixed shape, fixed volume
  LIQUID  → no fixed shape, fixed volume
  GAS     → no fixed shape, no fixed volume

🔑 CHANGES OF STATE:
  Solid  → Liquid  = Melting   (heat added)
  Liquid → Gas     = Evaporation/Boiling (heat added)
  Gas    → Liquid  = Condensation (heat removed)
  Liquid → Solid   = Freezing  (heat removed)
  Solid  → Gas     = Sublimation (e.g. dry ice)

📌 EXAMPLE:
  Water freezes at 0°C (melting point)
  Water boils at 100°C (boiling point)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "What is the chemical formula of water?", "a": "H₂O", "options": ["HO", "H₂O", "H₂O₂", "OH"]},
            {"q": "What are protons charged?", "a": "Positive", "options": ["Negative", "Positive", "Neutral", "Zero"]},
            {"q": "pH of 7 means?", "a": "Neutral", "options": ["Acid", "Base", "Neutral", "Alkaline"]},
            {"q": "Liquid to gas is called?", "a": "Evaporation", "options": ["Melting", "Freezing", "Evaporation", "Sublimation"]},
            {"q": "Atomic number = number of?", "a": "Protons", "options": ["Electrons", "Neutrons", "Protons", "Atoms"]},
        ]
    },

    "biology": {
        "topics": {
            "cells": """
📘 CELLS — BASIC UNIT OF LIFE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Cell = smallest living unit
• All living things are made of cells

🔑 TWO TYPES:
  Animal Cell → no cell wall, has centrioles
  Plant Cell  → has cell wall, chloroplasts, large vacuole

🔑 CELL PARTS:
  Nucleus        = control center (contains DNA)
  Cell Membrane  = controls what enters/exits
  Cytoplasm      = jelly-like fluid inside
  Mitochondria   = powerhouse (makes energy)
  Ribosomes      = make proteins
  Chloroplasts   = make food using sunlight (plants only)
  Cell Wall       = gives plant cells structure
  Vacuole        = storage space
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "photosynthesis": """
📘 PHOTOSYNTHESIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Process by which plants make their own food

🔑 EQUATION:
  6CO₂ + 6H₂O + Light → C₆H₁₂O₆ + 6O₂
  (Carbon dioxide + Water + Sunlight → Glucose + Oxygen)

🔑 NEEDED FOR PHOTOSYNTHESIS:
  ✅ Sunlight
  ✅ Water (from roots)
  ✅ Carbon dioxide (from air)
  ✅ Chlorophyll (green pigment in leaves)

📌 WHERE IT HAPPENS:
  In the chloroplasts of plant cells

🔑 IMPORTANCE:
  - Produces oxygen we breathe
  - Produces food for plants and animals
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "human body": """
📘 HUMAN BODY SYSTEMS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 MAJOR SYSTEMS:

  DIGESTIVE:  Breaks down food for energy
    Mouth → Esophagus → Stomach → Small Intestine → Large Intestine

  CIRCULATORY: Pumps blood around the body
    Heart, Arteries, Veins, Capillaries, Blood

  RESPIRATORY: Takes in oxygen, releases CO₂
    Nose → Trachea → Lungs → Diaphragm

  NERVOUS:  Controls body functions
    Brain, Spinal Cord, Nerves

  SKELETAL:  Supports and protects the body
    206 bones in adult human body

  MUSCULAR:  Enables movement
    Over 600 muscles in human body
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "Powerhouse of the cell is?", "a": "Mitochondria", "options": ["Nucleus", "Ribosome", "Mitochondria", "Vacuole"]},
            {"q": "Photosynthesis happens in?", "a": "Chloroplasts", "options": ["Nucleus", "Mitochondria", "Chloroplasts", "Ribosome"]},
            {"q": "How many bones in adult body?", "a": "206", "options": ["205", "206", "208", "210"]},
            {"q": "What does the nucleus contain?", "a": "DNA", "options": ["RNA only", "Proteins", "DNA", "Glucose"]},
            {"q": "Plant cells have ___ but animal cells don't?", "a": "Cell wall", "options": ["Nucleus", "Cell wall", "Ribosome", "Cytoplasm"]},
        ]
    },

    "history": {
        "topics": {
            "world war 2": """
📘 WORLD WAR 2 (1939–1945)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 CAUSES:
  - Rise of Adolf Hitler and Nazi Germany
  - German invasion of Poland (Sept 1, 1939)
  - Failure of appeasement policy

🔑 TWO SIDES:
  Allied Powers:  UK, USA, France, Soviet Union
  Axis Powers:    Germany, Italy, Japan

🔑 KEY EVENTS:
  1939 → Germany invades Poland
  1940 → Fall of France, Battle of Britain
  1941 → Germany attacks USSR, Japan attacks Pearl Harbor
  1944 → D-Day (Allied invasion of Normandy)
  1945 → Germany surrenders (May 8)
         USA drops atomic bombs on Japan
         Japan surrenders (Sept 2) → War ends

🔑 OUTCOME:
  - Over 70 million deaths
  - Formation of United Nations (UN)
  - Beginning of Cold War
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "ancient civilizations": """
📘 ANCIENT CIVILIZATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 MAJOR CIVILIZATIONS:

  MESOPOTAMIA (Iraq today):
    - One of the oldest civilizations
    - Developed writing (cuneiform)
    - Built between Tigris & Euphrates rivers

  ANCIENT EGYPT:
    - Ruled by Pharaohs
    - Built pyramids and sphinx
    - Developed hieroglyphics writing
    - River Nile was central to life

  ANCIENT GREECE:
    - Birthplace of democracy
    - Famous philosophers: Socrates, Plato, Aristotle
    - Olympic Games started here

  ANCIENT ROME:
    - Built huge empire across Europe
    - Created Roman law (basis of modern law)
    - Famous for Colosseum, aqueducts
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "independence movements": """
📘 INDEPENDENCE MOVEMENTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 PAKISTAN:
  - British ruled India since 1800s
  - Muhammad Ali Jinnah led Muslim League
  - Pakistan gained independence: August 14, 1947
  - India gained independence: August 15, 1947
  - Partition caused massive migration

🔑 USA:
  - American Revolution 1775–1783
  - Independence declared: July 4, 1776
  - Fought against British rule

🔑 KEY LEADERS:
  - Quaid-e-Azam (Pakistan)
  - Mahatma Gandhi (India)
  - George Washington (USA)
  - Nelson Mandela (South Africa)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "When did World War 2 start?", "a": "1939", "options": ["1935", "1939", "1941", "1945"]},
            {"q": "Pakistan gained independence in?", "a": "1947", "options": ["1945", "1946", "1947", "1948"]},
            {"q": "Ancient Olympics started in?", "a": "Ancient Greece", "options": ["Rome", "Egypt", "Ancient Greece", "Persia"]},
            {"q": "Who led Pakistan's independence movement?", "a": "Muhammad Ali Jinnah", "options": ["Allama Iqbal", "Muhammad Ali Jinnah", "Liaquat Ali", "Gandhi"]},
            {"q": "D-Day happened in which year?", "a": "1944", "options": ["1942", "1943", "1944", "1945"]},
        ]
    },

    "english": {
        "topics": {
            "grammar": """
📘 ENGLISH GRAMMAR BASICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 PARTS OF SPEECH:
  Noun        → name of a person, place, thing   (cat, Pakistan, love)
  Pronoun     → replaces a noun                  (he, she, it, they)
  Verb        → action or state                  (run, is, think)
  Adjective   → describes a noun                 (big, happy, red)
  Adverb      → describes a verb                 (quickly, very, well)
  Preposition → shows relationship               (in, on, at, under)
  Conjunction → joins words/sentences            (and, but, or, because)
  Interjection → expresses emotion               (Wow! Oh! Ouch!)

🔑 TENSES:
  Past:    I walked to school yesterday.
  Present: I walk to school every day.
  Future:  I will walk to school tomorrow.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "essay writing": """
📘 ESSAY WRITING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 ESSAY STRUCTURE:

  1. INTRODUCTION
     - Hook: interesting opening sentence
     - Background: brief context
     - Thesis: your main argument/point

  2. BODY PARAGRAPHS (at least 2-3)
     - Topic sentence (main idea of paragraph)
     - Supporting details and examples
     - Concluding sentence

  3. CONCLUSION
     - Restate your thesis
     - Summarize main points
     - Closing thought

🔑 TIPS FOR GOOD WRITING:
  ✅ Use varied sentence lengths
  ✅ Use transition words: however, therefore, furthermore
  ✅ Avoid repetition
  ✅ Proofread for spelling and grammar
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",

            "vocabulary": """
📘 USEFUL VOCABULARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔑 TRANSITION WORDS:
  To add:      furthermore, moreover, in addition
  To contrast: however, on the other hand, although
  To conclude: therefore, in conclusion, as a result
  To show time: firstly, then, finally, meanwhile

🔑 LITERARY DEVICES:
  Simile     → compares using "like" or "as"  (fast as lightning)
  Metaphor   → direct comparison              (life is a journey)
  Alliteration → same starting sound          (Peter Piper picked)
  Personification → giving human traits to things  (the wind howled)
  Hyperbole  → exaggeration                  (I've told you million times)

🔑 COMMON SPELLING RULES:
  i before e except after c: believe, receive
  Silent e rule: hope → hoping
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        },
        "quiz": [
            {"q": "What part of speech is 'quickly'?", "a": "Adverb", "options": ["Adjective", "Verb", "Adverb", "Noun"]},
            {"q": "'The wind howled' is an example of?", "a": "Personification", "options": ["Simile", "Metaphor", "Personification", "Alliteration"]},
            {"q": "Which is correct spelling?", "a": "Believe", "options": ["Beleive", "Believe", "Belive", "Beleave"]},
            {"q": "Introduction, Body, Conclusion is structure of?", "a": "Essay", "options": ["Poem", "Essay", "Story", "Letter"]},
            {"q": "'Fast as lightning' is an example of?", "a": "Simile", "options": ["Metaphor", "Simile", "Hyperbole", "Alliteration"]},
        ]
    }
}

# ─────────────────────────────────────────
#  STUDY TIPS (shown randomly)
# ─────────────────────────────────────────
STUDY_TIPS = [
    "💡 Study in short sessions (25 mins) with small breaks!",
    "💡 Teach what you learned to someone else — best way to remember!",
    "💡 Review your notes within 24 hours of learning for better memory.",
    "💡 Get 8 hours of sleep — your brain stores memories while sleeping!",
    "💡 Use colored pens and diagrams to make notes more memorable.",
    "💡 Practice past exam papers to prepare for tests.",
    "💡 Stay hydrated — drink water while studying!",
    "💡 Remove distractions: put your phone on silent while studying.",
    "💡 Start with the hardest subject when your energy is highest.",
    "💡 Read your notes aloud — it helps with memorization!",
]

# ─────────────────────────────────────────
#  FILE FOR SAVING NOTES
# ─────────────────────────────────────────
NOTES_FILE = "study_notes.json"


# ============================================================
#  FUNCTION 1: Load notes from file
# ============================================================
def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    return []


# ============================================================
#  FUNCTION 2: Save notes to file
# ============================================================
def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)
    print("✅ Notes saved!")


# ============================================================
#  FUNCTION 3: Show topics for a subject
# ============================================================
def study_topic(subject):
    """Show all available topics for a subject and let student pick one."""

    if subject not in KNOWLEDGE_BASE:
        print(f"❌ Subject '{subject}' not found!")
        return

    topics = KNOWLEDGE_BASE[subject]["topics"]

    print(f"\n📚 AVAILABLE TOPICS IN {subject.upper()}:")
    print("─" * 40)

    topic_list = list(topics.keys())  # Convert to list for indexing
    for i, topic in enumerate(topic_list, 1):
        print(f"  {i}. {topic.title()}")

    print("─" * 40)

    try:
        choice = int(input("Enter topic number: ")) - 1
        if 0 <= choice < len(topic_list):
            selected = topic_list[choice]
            print(topics[selected])  # Print the study content
        else:
            print("❌ Invalid number!")
    except ValueError:
        print("❌ Please enter a number!")


# ============================================================
#  FUNCTION 4: Take a quiz on a subject
# ============================================================
def take_quiz(subject):
    """Run a multiple choice quiz for a subject."""

    if subject not in KNOWLEDGE_BASE:
        print(f"❌ Subject '{subject}' not found!")
        return

    questions = KNOWLEDGE_BASE[subject]["quiz"]
    random.shuffle(questions)  # Shuffle so order is random

    # Ask how many questions
    try:
        num = int(input(f"\nHow many questions? (Max {len(questions)}): "))
        num = max(1, min(num, len(questions)))  # Keep within range
    except ValueError:
        num = 3

    questions = questions[:num]  # Take only selected number

    print(f"\n📝 QUIZ: {subject.upper()}")
    print("=" * 45)
    print("Type the letter of your answer (A/B/C/D)\n")

    score = 0  # Track correct answers

    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['q']}")

        # Shuffle options so answer isn't always same position
        options = q["options"][:]
        random.shuffle(options)

        letters = ["A", "B", "C", "D"]
        for letter, option in zip(letters, options):
            print(f"   {letter}) {option}")

        answer = input("\nYour answer: ").strip().upper()

        # Find what answer the student picked
        if answer in letters:
            chosen_index = letters.index(answer)
            chosen_answer = options[chosen_index]

            if chosen_answer == q["a"]:
                print("✅ Correct!\n")
                score += 1
            else:
                print(f"❌ Wrong! Correct answer: {q['a']}\n")
        else:
            print(f"⚠️ Invalid input. Correct answer was: {q['a']}\n")

    # Show final score
    print("=" * 45)
    percentage = (score / num) * 100
    print(f"🏆 YOUR SCORE: {score}/{num}  ({percentage:.0f}%)")

    if percentage == 100:
        print("🌟 PERFECT SCORE! Excellent work!")
    elif percentage >= 70:
        print("😊 Good job! Keep practicing!")
    elif percentage >= 50:
        print("📖 Not bad! Review the topics and try again.")
    else:
        print("💪 Keep studying! You'll do better next time!")
    print("=" * 45)


# ============================================================
#  FUNCTION 5: Add a personal study note
# ============================================================
def add_note(notes):
    print("\n📝 ADD A STUDY NOTE")
    print("─" * 35)
    subject = input("Subject: ").strip()
    note_text = input("Your note: ").strip()

    if note_text and subject:
        note = {
            "id": len(notes) + 1,
            "subject": subject,
            "note": note_text,
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        notes.append(note)
        save_notes(notes)
    else:
        print("⚠️ Subject and note cannot be empty!")

    return notes


# ============================================================
#  FUNCTION 6: View all notes
# ============================================================
def view_notes(notes):
    print("\n📚 YOUR STUDY NOTES")
    print("=" * 50)

    if not notes:
        print("No notes yet! Add your first note from the menu.")
        return

    for note in notes:
        print(f"\n🔖 #{note['id']}  |  Subject: {note['subject']}  |  {note['date']}")
        print(f"   {note['note']}")
        print("─" * 50)


# ============================================================
#  FUNCTION 7: Delete a note
# ============================================================
def delete_note(notes):
    view_notes(notes)
    if not notes:
        return notes

    try:
        note_id = int(input("\nEnter note # to delete: "))
        # Find the note with that ID
        notes = [n for n in notes if n["id"] != note_id]
        save_notes(notes)
        print(f"✅ Note #{note_id} deleted!")
    except ValueError:
        print("❌ Invalid input!")

    return notes


# ============================================================
#  FUNCTION 8: Study Timer (Pomodoro)
# ============================================================
def study_timer():
    print("\n⏱️  STUDY TIMER")
    print("─" * 30)
    print("1. Pomodoro Study (25 min)")
    print("2. Short Break (5 min)")
    print("3. Long Break (15 min)")
    print("4. Custom Timer")

    choice = input("\nChoose (1-4): ").strip()

    if choice == "1":
        minutes, label = 25, "📚 Study Session"
    elif choice == "2":
        minutes, label = 5, "☕ Short Break"
    elif choice == "3":
        minutes, label = 15, "😴 Long Break"
    elif choice == "4":
        try:
            minutes = int(input("Enter minutes: "))
            label = "⏱️ Custom Timer"
        except ValueError:
            print("❌ Invalid. Using 10 mins.")
            minutes, label = 10, "Custom Timer"
    else:
        print("❌ Invalid choice.")
        return

    total_seconds = minutes * 60
    print(f"\n🚀 Starting {label} — {minutes} minute(s)")
    print("Press CTRL+C to stop.\n")

    try:
        for remaining in range(total_seconds, 0, -1):
            m = remaining // 60
            s = remaining % 60
            print(f"\r⏳ Time left: {m:02d}:{s:02d} ", end="")
            time.sleep(1)
        print(f"\n\n🔔 DONE! {label} complete! Great work!")
    except KeyboardInterrupt:
        print("\n\n⛔ Timer stopped early.")


# ============================================================
#  FUNCTION 9: Show a random study tip
# ============================================================
def show_tip():
    tip = random.choice(STUDY_TIPS)
    print(f"\n{tip}")


# ============================================================
#  FUNCTION 10: Show all available subjects
# ============================================================
def show_subjects():
    print("\n📚 AVAILABLE SUBJECTS:")
    print("─" * 30)
    subjects = list(KNOWLEDGE_BASE.keys())
    for i, subject in enumerate(subjects, 1):
        topic_count = len(KNOWLEDGE_BASE[subject]["topics"])
        quiz_count = len(KNOWLEDGE_BASE[subject]["quiz"])
        print(f"  {i}. {subject.title():<15} ({topic_count} topics, {quiz_count} quiz questions)")
    print("─" * 30)
    return subjects


# ============================================================
#  FUNCTION 11: Subject selection menu
# ============================================================
def select_subject():
    """Let the user pick a subject by number."""
    subjects = show_subjects()
    try:
        choice = int(input("\nEnter subject number: ")) - 1
        if 0 <= choice < len(subjects):
            return subjects[choice]
        else:
            print("❌ Invalid number!")
            return None
    except ValueError:
        print("❌ Please enter a number!")
        return None


# ============================================================
#  MAIN MENU
# ============================================================
def print_menu(name):
    print("\n" + "=" * 55)
    print(f"    📚 STUDY ASSISTANT  |  Hello, {name}! 👋")
    print("=" * 55)
    print("  1. 📖  Study a Topic")
    print("  2. 📝  Take a Quiz")
    print("  3. 🗒️   Add a Study Note")
    print("  4. 📚  View My Notes")
    print("  5. 🗑️   Delete a Note")
    print("  6. ⏱️   Study Timer")
    print("  7. 💡  Get a Study Tip")
    print("  8. 🚪  Exit")
    print("=" * 55)


# ============================================================
#  MAIN PROGRAM
# ============================================================
def main():
    # Welcome screen
    print("\n" + "★" * 55)
    print("       📚 WELCOME TO AI STUDY ASSISTANT 📚")
    print("       Your Smart Study Buddy — No Internet Needed!")
    print("★" * 55)

    name = input("\nEnter your name: ").strip() or "Student"
    print(f"\n🎓 Hello, {name}! Ready to study smart today?")

    # Show a tip at startup
    show_tip()

    # Load saved notes
    notes = load_notes()
    print(f"📂 Loaded {len(notes)} saved note(s).")

    # ── MAIN LOOP ──
    while True:
        print_menu(name)
        choice = input("\nEnter your choice (1-8): ").strip()

        # 1. Study a topic
        if choice == "1":
            subject = select_subject()
            if subject:
                study_topic(subject)

        # 2. Take a quiz
        elif choice == "2":
            subject = select_subject()
            if subject:
                take_quiz(subject)

        # 3. Add note
        elif choice == "3":
            notes = add_note(notes)

        # 4. View notes
        elif choice == "4":
            view_notes(notes)

        # 5. Delete note
        elif choice == "5":
            notes = delete_note(notes)

        # 6. Study timer
        elif choice == "6":
            study_timer()

        # 7. Study tip
        elif choice == "7":
            show_tip()

        # 8. Exit
        elif choice == "8":
            print(f"\n👋 Goodbye, {name}! Keep studying hard! 🌟")
            print("Your notes are saved. See you next time!\n")
            break

        else:
            print("❌ Invalid choice! Enter a number from 1 to 8.")

        input("\n[Press Enter to continue...]")


# ─────────────────────────────────────────
#  RUN THE PROGRAM
# ─────────────────────────────────────────
if __name__ == "__main__":
    main()