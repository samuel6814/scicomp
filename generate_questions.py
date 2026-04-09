import json
import random

# Base contents
linux_content = """
### What's Scientific Computing?
Using computers to analyze and solve problems, such as automating daunting and repetitive tasks (e.g., huge-size matrix vector operations). It allows the study of mathematical models of physical phenomena.

### Linux File System
- **Filesystem Types:** ext2, ext3, ext4, nfs
- **FHS:** Filesystem Hierarchy Standard

### Basic Commands
- `pwd`: present working directory
- `ls`: list files/directories
- `cd`: change directory (`cd ..` moves one directory back)
- `touch`: create new files
- `mkdir`: create new directory
- `cp`: copy files & directories (use `-r` for recursive copy)
- `mv`: move/rename file & directories
- `rm`: delete files & directories
"""

cli_content = """
### Shell Tools & Programs
- **echo**: Display lines of text or string. Options `-e` allows format changes, `-n` removes preceding newline. Redirect to a file using `>`, append using `>>`.
- **grep**: Match string pattern in text. Options: `-i` (case-insensitive), `-c` (count), `-v` (inverse matching).
- **cut**: Cut out sections of a line of text. Options: `-b` (bytes), `-c` (characters), `-f` (fields, `-d` denotes delimiter).
- **paste**: Join content of files horizontally using tab as a default delimiter.
- **awk**: Text processing, data extraction and reporting tool. Splits each input line into fields.
- **sed**: Stream editor for parsing and transforming text. Example: `sed s/Kinetic/Total/ data.dat`

### Practical Examples
- Extracting characters 2 and 4: `cut -c 2,4 williamsfam.txt`
- Merging files: `paste firstnames.txt lastnames.txt > fullnames.txt`
- Getting final energy from an output file: `grep "final" N2H4_qe_output.txt | tail -n 1`
"""

python_content = """
### Why Python?
- Interpreted (NOT compiled like C++ or FORTRAN)
- Dynamically-typed, interactive, simple syntax.
- Version 3.7+ is recommended over 2.7.
- Use Jupyter (ipython) Notebooks for rich text, equations, graphics, and code.

### Variables & Data Types
Variables take on the data type assigned: strings, integers, floating point, booleans.
Operators include arithmetic (`+, -, *, /, //, %, **`) and logical (`==, <, >, and, or, not`).

### Data Storage
- **Lists:** Ordered, mutable collections (e.g., `x = ["Hey", 5, 8.7]`).
- **Tuples:** Ordered, immutable collections (e.g., `y = ("hello", "hi")`).
- **Dictionaries:** Key-value mappings (e.g., `w = {"foo": 1.0}`).

### Control Structures
- **If Statements:** `if`, `elif`, `else` logic.
- **Loops:** `for i in z:`, `while a:`. Combined with intrinsic functions like `range()` and `len()`.
"""

def generate_linux_questions():
    questions = []
    
    # 1. CD variation
    for i in range(1, 11):
        questions.append({
            "id": f"linux_q{i}",
            "type": "mcq",
            "question": f"Which command is used to change directory into folder{i}?",
            "options": [f"mkdir folder{i}", f"ls folder{i}", f"cd folder{i}", f"mv folder{i}"],
            "answer": 2
        })
    
    # 2. MKDIR variation
    for i in range(11, 21):
        questions.append({
            "id": f"linux_q{i}",
            "type": "text",
            "question": f"Write the command to create a new directory named 'project_{i}'.",
            "answer": f"mkdir project_{i}",
            "placeholder": "Enter bash command..."
        })
        
    # 3. TOUCH variation
    for i in range(21, 31):
        questions.append({
            "id": f"linux_q{i}",
            "type": "mcq",
            "question": f"Which command creates an empty file named 'blank_{i}.txt'?",
            "options": [f"touch blank_{i}.txt", f"echo blank_{i}.txt", f"pwd blank_{i}.txt", f"cat blank_{i}.txt"],
            "answer": 0
        })

    # 4. CP variation
    for i in range(31, 41):
        questions.append({
            "id": f"linux_q{i}",
            "type": "text",
            "question": f"Write the command to recursively copy directory 'src{i}' to 'dest{i}'.",
            "answer": f"cp -r src{i} dest{i}",
            "placeholder": "Enter bash command..."
        })
        
    # 5. RM variation
    for i in range(41, 51):
        questions.append({
            "id": f"linux_q{i}",
            "type": "mcq",
            "question": f"What does 'rm file{i}.txt' do?",
            "options": ["Creates a file", "Copies a file", "Deletes a file", "Moves a file"],
            "answer": 2
        })

    # Add 2 more mixed to make sure we hit 50+
    questions.append({
            "id": f"linux_q51",
            "type": "mcq",
            "question": "What does 'pwd' stand for?",
            "options": ["Print working device", "Print working directory", "Print word document", "Password"],
            "answer": 1
    })
    questions.append({
            "id": f"linux_q52",
            "type": "mcq",
            "question": "What filesystem hierarchy standard is mentioned??",
            "options": ["FAT32", "NTFS", "FHS", "EXT5"],
            "answer": 2
    })
    random.shuffle(questions)
    return questions[:50]


def generate_cli_questions():
    questions = []
    
    # 1. GREP variation
    for i in range(1, 15):
        questions.append({
            "id": f"cli_q{i}",
            "type": "text",
            "question": f"Write the command to do a case-insensitive search for 'error{i}' in 'log.txt'.",
            "answer": f"grep -i error{i} log.txt",
            "placeholder": "Enter bash command..."
        })
        
    # 2. CUT variation
    for i in range(15, 25):
        questions.append({
            "id": f"cli_q{i}",
            "type": "text",
            "question": f"Write the command to cut character {i} from 'data.txt'.",
            "answer": f"cut -c {i} data.txt",
            "placeholder": "Enter bash command..."
        })
        
    # 3. ECHO variation
    for i in range(25, 40):
        questions.append({
            "id": f"cli_q{i}",
            "type": "mcq",
            "question": f"Which command appends 'line{i}' to 'file.txt'?",
            "options": [f"echo line{i} < file.txt", f"echo line{i} > file.txt", f"echo line{i} >> file.txt", f"cat line{i} >> file.txt"],
            "answer": 2
        })
        
    # 4. PASTE / AWK
    for i in range(40, 52):
        questions.append({
            "id": f"cli_q{i}",
            "type": "mcq",
            "question": f"Which tool is best for splitting data row {i} into columns and printing field 2?",
            "options": ["sed", "awk", "grep", "paste"],
            "answer": 1
        })
        
    random.shuffle(questions)
    return questions[:50]

def generate_python_questions():
    questions = []
    
    # 1. LISTS 
    for i in range(1, 15):
        questions.append({
            "id": f"python_q{i}",
            "type": "mcq",
            "question": f"How do you initialize an empty list to variable x{i}?",
            "options": [f"x{i} = ()", f"x{i} = []", f"x{i} = {{}}", f"x{i} = list()"],
            "answer": 1
        })
        
    # 2. DICTS
    for i in range(15, 28):
        questions.append({
            "id": f"python_q{i}",
            "type": "mcq",
            "question": f"Which creates a dictionary w{i} with key 'foo' and value 1.0?",
            "options": [f"w{i} = ['foo', 1.0]", f"w{i} = ('foo', 1.0)", f"w{i} = {{'foo': 1.0}}", f"w{i} = {{'foo' => 1.0}}"],
            "answer": 2
        })
        
    # 3. OPERATIONS
    for i in range(28, 40):
        ans = i % 2 == 0
        questions.append({
            "id": f"python_q{i}",
            "type": "text",
            "question": f"Is this a logical operator in Python? {'==' if ans else '++'}",
            "answer": "Yes" if ans else "No",
            "placeholder": "Yes or No..."
        })
        
    # 4. MISC
    for i in range(40, 52):
        questions.append({
            "id": f"python_q{i}",
            "type": "mcq",
            "question": f"Which keyword checks another condition if the first `if` fails?",
            "options": ["else", "elif", "else if", "elseif"],
            "answer": 1
        })

    random.shuffle(questions)
    return questions[:50]

course_data = [
    {
        "id": "linux-basics",
        "title": "Linux Basics",
        "description": "Introduction to Scientific Computing and Linux command line basics.",
        "content": linux_content,
        "quiz": generate_linux_questions()
    },
    {
        "id": "cli-tools",
        "title": "Advanced CLI Tools",
        "description": "Explore powerful command-line utilities like grep, cut, paste, and awk for text extraction.",
        "content": cli_content,
        "quiz": generate_cli_questions()
    },
    {
        "id": "python-basics",
        "title": "Python Fundamentals",
        "description": "Learn Python as a scientific computing tool, focusing on variables, logic, and loops.",
        "content": python_content,
        "quiz": generate_python_questions()
    }
]

file_content = "export const courseData = " + json.dumps(course_data, indent=2) + ";"

with open("src/data/courseData.js", "w") as f:
    f.write(file_content)

print("Generated courseData.js with 150 questions total.")
