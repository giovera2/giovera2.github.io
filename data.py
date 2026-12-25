# Everything the website says about you lives in this file.
# Edit the text, save and refresh the page.

NAME = "Giovanni Vera"
INTRO = (
    "Computer science senior at the University of Illinois Urbana-Champaign. "
    "I build network servers, VR combat systems and robots, "
    "and I have fabricated chips in a cleanroom."
)
STATUS = "Graduating May 2027 and looking for a full-time software role."

EMAIL = "iamgiovannivera@gmail.com"
GITHUB = "https://github.com/giovera2"
LINKEDIN = "https://www.linkedin.com/in/giovanni-vera14"

# "art" picks the drawing: network, elements, robot, keypad or towers.
PROJECTS = [
    {
        "name": "Network File System",
        "about": "Client and server, team of 2",
        "description": "A client library and server in C that let one computer work with files stored on another.",
        "points": [
            "Designed a custom TCP protocol that rejects malformed requests",
            "Built an epoll-based server that keeps running when a client fails",
            "Used fsync to preserve confirmed writes after a crash",
        ],
        "tools": ["C", "TCP sockets", "epoll", "Git"],
        "art": "network",
    },
    {
        "name": "Elemental VR Fighter",
        "about": "VR fighting game, team of 4",
        "description": "A one-on-one VR duel where players trace gestures to throw fire, water, earth and air.",
        "points": [
            "Built the gesture recognition that tracks hand paths and triggers four attacks",
            "Wrote custom HLSL shaders for the combat effects",
        ],
        "tools": ["Unity", "C#", "HLSL", "Git"],
        "art": "elements",
    },
    {
        "name": "Cybertruck Robot",
        "about": "Engineering Week competition",
        "description": "A competition robot with a 3D printed shell. It placed in the top 5 school-wide in 2025.",
        "points": [
            "Programmed the Arduino controller",
            "Built the chassis and electrical system with a team",
            "Designed the shell in CAD and 3D printed it",
        ],
        "tools": ["Arduino", "C++", "CAD", "3D printing"],
        "art": "robot",
    },
    {
        "name": "Shiny Hunters Simulator",
        "about": "VR escape room, team of 4",
        "description": "A four-room escape game set in a campus building during a security lockdown.",
        "points": [
            "Built the final room and its number-code locks",
            "Wrote one reusable keypad script that runs three separate keypads",
        ],
        "tools": ["Unity", "C#", "XR Interaction Toolkit", "Git"],
        "art": "keypad",
    },
    {
        "name": "The Dreamers",
        "about": "VR management game, team of 4",
        "description": "A city management game with a tower-defense district.",
        "points": [
            "Built the tower-defense district with grid placement, enemy waves and upgrades",
            "Balanced the difficulty so enemies speed up with each purchase",
        ],
        "tools": ["Unity", "C#", "Git"],
        "art": "towers",
    },
]

EXPERIENCE = [
    {
        "role": "Intern",
        "place": "Illinois Semiconductor Workforce Network, UIC",
        "dates": "Summer 2025",
        "text": "Produced chip prototypes in a cleanroom using etching, doping and photolithography.",
    },
    {
        "role": "Near Peer Tutor",
        "place": "Wilbur Wright College",
        "dates": "Jan 2024 to May 2025",
        "text": "Tutored more than 25 students in calculus, chemistry and statics.",
    },
    {
        "role": "Teaching Assistant",
        "place": "City Colleges of Chicago",
        "dates": "Aug to Dec 2024",
        "text": "Mentored three student teams and coached their final pitches to an audience of 200.",
    },
    {
        "role": "STEAMbassador Intern",
        "place": "Northwestern University",
        "dates": "Jun to Aug 2024",
        "text": "Mentored middle school students in coding, robotics and game design.",
    },
]

SKILLS = {
    "Languages": ["C", "C++", "C#", "Python", "Java", "HLSL"],
    "Systems": ["Linux", "TCP sockets", "epoll", "POSIX threads", "Asynchronous I/O"],
    "Tools": ["Unity", "XR Interaction Toolkit", "Arduino", "GDB", "Git and GitHub", "Fusion 360"],
}

EDUCATION = [
    {
        "school": "University of Illinois Urbana-Champaign",
        "degree": "Bachelor of Science in Computer Science",
        "detail": "Expected May 2027, 3.7 GPA",
    },
    {
        "school": "Wilbur Wright College",
        "degree": "Associate in Engineering Science",
        "detail": "2023 to 2025",
    },
]
