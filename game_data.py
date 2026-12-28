
import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(BASE_DIR, "progress.csv")


CASES = [
    {
        "id": "001",
        "title": "The Midnight Mansion",
        "category": "MURDER MYSTERY",
        "difficulty": "Easy",
        "description": "A wealthy businessman was found unconscious in his locked study. Three people were inside the mansion. One is hiding the truth.",
        "victim": "Richard Blackwood",
        "location": "Blackwood Mansion",
        "suspects": [
            {
                "name": "Eleanor Blackwood",
                "role": "Wife",
                "statement": "I was reading in my bedroom.",
                "secret": "I argued with Richard about his will."
            },
            {
                "name": "Daniel Blackwood",
                "role": "Son",
                "statement": "I was in the garden making a call.",
                "secret": "I was planning to leave the family."
            },
            {
                "name": "Victor Hale",
                "role": "Butler",
                "statement": "I was preparing dinner.",
                "secret": "I knew about the secret passage behind the study."
            }
        ],
        "clues": [
            ("Broken Clock", "The clock stopped at 10:15 PM."),
            ("Garden Footprints", "Footprints were found near the garden entrance."),
            ("Secret Passage", "A hidden passage connects the study to the kitchen."),
            ("Dinner Record", "The kitchen record shows dinner preparation ended much earlier.")
        ],
        "culprit": "Victor Hale",
        "explanation": "Victor used the secret passage to enter the study. The kitchen record contradicted his statement."
    },
    {
        "id": "002",
        "title": "The Missing Diamond",
        "category": "THEFT MYSTERY",
        "difficulty": "Easy",
        "description": "A priceless diamond disappeared during a private museum exhibition.",
        "victim": "Royal Museum",
        "location": "Royal Museum",
        "suspects": [
            {
                "name": "Olivia Stone",
                "role": "Curator",
                "statement": "I was checking the visitor register.",
                "secret": "I had access to the display room."
            },
            {
                "name": "Mark Evans",
                "role": "Security Guard",
                "statement": "I never left the security room.",
                "secret": "I temporarily disabled a camera."
            },
            {
                "name": "Sophie Reed",
                "role": "Cleaner",
                "statement": "I was cleaning the hallway.",
                "secret": "I found a key near the gallery."
            }
        ],
        "clues": [
            ("Camera Footage", "The gallery camera was disabled for several minutes."),
            ("Silver Key", "A security room key was found near the display."),
            ("Security Log", "The log records a manual camera shutdown."),
            ("Empty Display", "The display was opened using an employee access code.")
        ],
        "culprit": "Mark Evans",
        "explanation": "Mark disabled the camera and used his security access to open the display."
    },
    {
        "id": "003",
        "title": "The Last Train",
        "category": "MYSTERY",
        "difficulty": "Medium",
        "description": "A valuable briefcase vanished from a moving train. Three passengers were near the luggage compartment.",
        "victim": "Mr. Thomas",
        "location": "Northern Express",
        "suspects": [
            {
                "name": "Alex Carter",
                "role": "Businessman",
                "statement": "I slept throughout the journey.",
                "secret": "I was carrying an identical briefcase."
            },
            {
                "name": "Mia Wilson",
                "role": "Journalist",
                "statement": "I was writing notes.",
                "secret": "I photographed the luggage compartment."
            },
            {
                "name": "Noah Miller",
                "role": "Student",
                "statement": "I was listening to music.",
                "secret": "I changed seats during the journey."
            }
        ],
        "clues": [
            ("Ticket Record", "One passenger changed seats after boarding."),
            ("Photograph", "A photograph shows someone standing beside the compartment."),
            ("Duplicate Briefcase", "An identical briefcase was found under a passenger's seat."),
            ("Seat Inspection", "A passenger's original seat was empty during the theft.")
        ],
        "culprit": "Alex Carter",
        "explanation": "Alex switched the original briefcase with an identical one."
    },
    {
        "id": "004",
        "title": "The Vanishing Painting",
        "category": "ART MYSTERY",
        "difficulty": "Medium",
        "description": "A famous painting vanished from an art gallery before an important auction.",
        "victim": "Grand Art Gallery",
        "location": "Grand Art Gallery",
        "suspects": [
            {
                "name": "Isabella Moore",
                "role": "Artist",
                "statement": "I was painting in my studio.",
                "secret": "I created a copy of the painting."
            },
            {
                "name": "James Cole",
                "role": "Gallery Manager",
                "statement": "I checked the gallery doors.",
                "secret": "I knew the artwork storage system."
            },
            {
                "name": "Lily Brooks",
                "role": "Art Student",
                "statement": "I was sketching near the entrance.",
                "secret": "I noticed a suspicious frame."
            }
        ],
        "clues": [
            ("Paint Marks", "Fresh paint was found on the empty frame."),
            ("Storage Register", "A storage entry was recorded using the manager's card."),
            ("Duplicate Canvas", "A similar canvas was found inside storage."),
            ("Door Report", "The storage room was accessed even though the main doors were locked.")
        ],
        "culprit": "James Cole",
        "explanation": "James replaced the original painting with a duplicate and moved the real artwork into storage."
    },
    {
        "id": "005",
        "title": "The Silent Library",
        "category": "SECRET MYSTERY",
        "difficulty": "Hard",
        "description": "An ancient manuscript disappeared from a university library. Only three people had access.",
        "victim": "University Library",
        "location": "Old University Library",
        "suspects": [
            {
                "name": "Professor Allen",
                "role": "Historian",
                "statement": "I was studying in my office.",
                "secret": "I researched the manuscript for years."
            },
            {
                "name": "Grace Turner",
                "role": "Librarian",
                "statement": "I locked the library at closing time.",
                "secret": "I had an additional library key."
            },
            {
                "name": "Ethan Brooks",
                "role": "Student",
                "statement": "I left before the library closed.",
                "secret": "I requested the manuscript several times."
            }
        ],
        "clues": [
            ("Dust Pattern", "A clean rectangular mark showed where the manuscript was stored."),
            ("Old Key", "An old library key was found behind a bookshelf."),
            ("Research Notes", "The professor knew the manuscript's exact location."),
            ("Closing Register", "An additional key was checked out before closing.")
        ],
        "culprit": "Grace Turner",
        "explanation": "Grace had access to the additional key and controlled the library closing procedure."
    }
]


def get_default_progress():
    return {
        "completed": False,
        "score": 0,
        "notes": "",
        "discovered": []
    }


def default_progress():
    return get_default_progress()


def load_progress():
    result = {}

    if not os.path.exists(SAVE_FILE):
        return result

    try:
        with open(SAVE_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                case_id = row.get("case_id")

                if not case_id:
                    continue

                discovered_text = row.get("discovered", "")

                result[case_id] = {
                    "completed": row.get("completed", "False") == "True",
                    "score": int(row.get("score") or 0),
                    "notes": row.get("notes") or "",
                    "discovered": discovered_text.split("|") if discovered_text else []
                }

    except (OSError, ValueError, KeyError):
        return {}

    return result


def save_progress(progress):
    fields = [
        "case_id",
        "completed",
        "score",
        "notes",
        "discovered"
    ]

    with open(SAVE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for case_id, data in progress.items():
            writer.writerow({
                "case_id": case_id,
                "completed": data["completed"],
                "score": data["score"],
                "notes": data["notes"],
                "discovered": "|".join(data["discovered"])
            })


def get_case(case_id):
    for case in CASES:
        if case["id"] == case_id:
            return case

    return None
