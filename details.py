# The extra text on each project's own page.
#
# The name in quotes must match the project's name in data.py exactly.
# Anything left empty ("" or []) stays hidden on the website.
#
# To add a picture, put it in static/projects/ and list it like this:
#   "images": [{"file": "robot.jpg", "caption": "The finished robot"}],
#
# To add a link:
#   "links": [{"label": "Watch the demo", "url": "https://..."}],

DETAILS = {
    "Network File System": {
        "overview": (
            "This project lets a program on one computer work with files stored on another. "
            "It has two parts: a client library that programs call, and a server that holds the files. "
            "My partner and I built it in C."
        ),
        "steps": [
            "A program calls a function in the client library.",
            "The library sends the request to the server over TCP.",
            "The server uses epoll to watch its connections and handle requests as they arrive.",
            "The server sends back the result, and the library returns it to the program.",
        ],
        "challenge": "",
        "learned": "",
        "images": [],
        "links": [],
    },
    "Elemental VR Fighter": {
        "overview": (
            "This is a VR fighting game where the player's own movement is the controller. "
            "Two players face each other, dodge with their bodies and attack by tracing gestures. "
            "I built the elemental attack system on a team of four."
        ),
        "steps": [
            "Invisible zones around the player track the path each hand takes.",
            "The game matches that path to one of four gestures.",
            "The matching attack launches: fire, water, earth or air.",
            "If it hits, the opponent loses health.",
        ],
        "challenge": "",
        "learned": "",
        "images": [],
        "links": [],
    },
    "Cybertruck Robot": {
        "overview": (
            "My team built this robot for the Engineering Week competition. "
            "I worked on the code, the hardware and the 3D printed shell. "
            "It placed in the top 5 school-wide in 2025."
        ),
        "steps": [
            "The chassis holds the wheels, wiring and controller.",
            "The Arduino runs the code that controls the robot.",
            "The electrical system connects the Arduino to the other components.",
            "The 3D printed shell covers and protects the parts inside.",
        ],
        "challenge": "",
        "learned": "",
        "images": [],
        "links": [],
    },
    "Shiny Hunters Simulator": {
        "overview": (
            "This VR escape room takes place in a campus building during a security lockdown. "
            "Players solve puzzles in four rooms to restore the power and get out. "
            "Each teammate took part of the game, and I built the final room."
        ),
        "steps": [
            "The player finds a code and enters it on a keypad.",
            "The keypad script checks whether the code is correct.",
            "A correct code updates the game's progress.",
            "That unlocks the next part of the room.",
        ],
        "challenge": "",
        "learned": "",
        "images": [],
        "links": [],
    },
    "The Dreamers": {
        "overview": (
            "This is a VR management game built around a city with different districts. "
            "I designed and built the tower-defense district on a team of four."
        ),
        "steps": [
            "The player places towers on a grid.",
            "Enemies arrive in waves.",
            "The player uses in-game money to build and upgrade towers.",
            "Each purchase makes enemies appear faster, so timing matters.",
        ],
        "challenge": "",
        "learned": "",
        "images": [],
        "links": [],
    },
}
