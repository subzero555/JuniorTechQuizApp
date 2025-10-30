  
# trivia_quiz.py
import random

QUESTIONS = [
    {
        "text": "1) Who is widely known as the father of the computer?",
        "choices": ["A) Alan Turing", "B) Charles Babbage", "C) John von Neumann", "D) Tim Berners-Lee"],
        "answer": "B",
        "why": "Babbage designed the Analytical Engine, a general-purpose mechanical computer."
    },
    {
        "text": "2) What does CPU stand for?",
        "choices": ["A) Central Process Unit", "B) Computer Processing Unit", "C) Central Processing Unit", "D) Core Processing Utility"],
        "answer": "C",
        "why": "CPU = Central Processing Unit, the 'brain' that executes instructions."
    },
    {
        "text": "3) Which of these is an operating system?",
        "choices": ["A) Python", "B) Linux", "C) HDMI", "D) JSON"],
        "answer": "B",
        "why": "Linux is an operating system; Python is a language, HDMI a connector, JSON a data format."
    },
    {
        "text": "4) In Python, which symbol starts a comment?",
        "choices": ["A) //", "B) <!-- -->", "C) #", "D) /* */"],
        "answer": "C",
        "why": "Python uses the hash symbol (#) for single-line comments."
    },
    {
        "text": "5) Which protocol secures web traffic with encryption?",
        "choices": ["A) HTTP", "B) FTP", "C) SMTP", "D) HTTPS"],
        "answer": "D",
        "why": "HTTPS = HTTP over TLS/SSL; it encrypts data between browser and server."
    },
    {
        "text": "6) What is RAM primarily used for?",
        "choices": ["A) Long-term storage", "B) Processing graphics only", "C) Temporary working memory", "D) Backing up files to the cloud"],
        "answer": "C",
        "why": "RAM stores data the CPU needs right now; it’s fast and volatile."
    },
    {
        "text": "7) Which HTML tag is used for the largest heading?",
        "choices": ["A) <h1>", "B) <head>", "C) <title>", "D) <header>"],
        "answer": "A",
        "why": "<h1> is the top-level heading in HTML."
    },
    {
        "text": "8) What does DNS do?",
        "choices": ["A) Encrypts websites", "B) Converts domain names to IP addresses", "C) Blocks malware", "D) Speeds up CPUs"],
        "answer": "B",
        "why": "DNS is the 'phonebook' of the internet, mapping names to IPs."
    },
    {
        "text": "9) Which Python data type stores key–value pairs?",
        "choices": ["A) List", "B) Tuple", "C) Dictionary", "D) Set"],
        "answer": "C",
        "why": "Dictionaries hold key–value pairs like {'name': 'Ada'}."
    },
    {
        "text": "10) Git is mainly used for…",
        "choices": ["A) Image editing", "B) Version control", "C) Web hosting", "D) Virus scanning"],
        "answer": "B",
        "why": "Git tracks changes in code (version control)."
    },
    {
        "text": "11) Which file is commonly used to ignore files in Git?",
        "choices": ["A) README.md", "B) package.json", "C) .gitignore", "D) ignore.txt"],
        "answer": "C",
        "why": "Place patterns in .gitignore to prevent committing them."
    },
    {
        "text": "12) Which HTTP status code means 'Not Found'?",
        "choices": ["A) 200", "B) 301", "C) 404", "D) 500"],
        "answer": "C",
        "why": "404 Not Found indicates the resource does not exist at the URL."
    },
    {
        "text": "13) In Python, what does len([1,2,3]) return?",
        "choices": ["A) 2", "B) 3", "C) [1,2,3]", "D) Error"],
        "answer": "B",
        "why": "len returns the number of items in the list, which is 3."
    },
    {
        "text": "14) What does 'responsive design' mean in web design?",
        "choices": ["A) The site is always online",
                     "B) The site adjusts layout across devices",
                     "C) The site loads without internet",
                     "D) The site uses only HTML"],
        "answer": "B",
        "why": "Responsive layouts adapt to screens (phone, tablet, desktop)."
    },
    {
        "text": "15) Which of these best describes phishing?",
        "choices": ["A) Testing website performance",
                     "B) Illegally copying software",
                     "C) Tricking users to reveal sensitive info",
                     "D) Encrypting data for safety"],
        "answer": "C",
        "why": "Phishing is social engineering to steal passwords, etc."
    }
]  

def ask_question(q):
    """Ask one multiple-choice question; return True if correct."""
    print("\n" + q["text"])
    for opt in q["choices"]:
        print(opt)
    user = input("Your answer (A, B, C, or D): ").strip().upper()
    while user not in {"A", "B", "C", "D"}:
        user = input("Please enter A, B, C, or D: ").strip().upper()
    if user == q["answer"]:
        print("✅ Correct!", end=" ")
        print(q["why"])
        return True
    else:
        print(f"❌ Incorrect. Correct answer: {q['answer']}.", end=" ")
        print(q["why"])
        return False

def main():
    print("🎉 Welcome to the Python Trivia Quiz! 🎉")
    print("15 questions. Good luck!\n")

    questions = QUESTIONS[:]  # copy
    random.shuffle(questions)

    score = 0
    for q in questions:
        if ask_question(q):
            score += 1

    print("\n🎯 Quiz complete!")
    print(f"Your score: {score} / {len(questions)}")

    # Feedback band
    if score == 15:
        print("🌟 Perfect! You’re a trivia ace!")
    elif score >= 12:
        print("👏 Excellent work—strong knowledge!")
    elif score >= 8:
        print("👍 Good job—keep learning!")
    else:
        print("💡 Keep practicing—you’ll get there!")

if __name__ == "__main__":
    main()


## How to run

#1. Copy the code into a file named `trivia_quiz.py`.
#2. In your terminal/PowerShell:


  # python trivia_quiz.py

#3. Answer with **A/B/C/D**. Your score and explanations will show as you go.

