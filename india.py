import os
import re
from collections import Counter
from datetime import datetime

# ------------------------------
# Configuration
# ------------------------------
PLAYERS = {
'Rohit Sharma',
'Virat Kohli',
'Shubman Gill',
'KL Rahul',
'Shreyas Iyer',
'Suryakumar Yadav',
'Rishabh Pant',
'Ishan Kishan',
'All-Rounders',
'Hardik Pandya',
'Ravindra Jadeja',
'Axar Patel',
'Washington Sundar',
'Bowlers',
'Jasprit Bumrah',
'Mohammed Shami',
'Mohammed Siraj',
'Arshdeep Singh',
'Kuldeep Yadav',
'Yuzvendra Chaha',
'Emerging / Young Players',
'Ruturaj Gaikwad',
'Tilak Varma',
'Rinku Singh',
'Sanju Samson',
'Shivam Dube',
'Mukesh Kumar',
'Prasidh Krishna',
}

RESUME_FILE = 'resume.txt'
JOB_FILE = 'job_description.txt'
REPORT_FILE = 'analysis_report.txt'


# ------------------------------
# File Creation Functions
# ------------------------------
def create_sample_files():
    """Create sample resume and job description files if they don't exist."""

    if not os.path.exists(RESUME_FILE):
        with open(RESUME_FILE, 'w', encoding='utf-8') as file:
            file.write('''INDIAN CRICKET TEAM
Email: indiancricketteam@gmail.com
Phone: 8943732546

Players:
Rohit Sharma,
Virat Kohli,
Shubman Gill,
KL Rahul,
Shreyas Iyer,
Suryakumar Yadav,
Rishabh Pant,
Ishan Kishan,
All-Rounders,
Hardik Pandya,
Ravindra Jadeja,
Axar Patel,
Washington Sundar,
Bowlers,
Jasprit Bumrah,
Mohammed Shami,
Mohammed Siraj,
Arshdeep Singh,
Kuldeep Yadav,
Yuzvendra Chahal

Experience:
Strong and experienced batting lineup
World-class fast bowlers and spinners
Depth in all-rounders
Excellent fielding standards
High adaptability in all formats
''')

    if not os.path.exists(JOB_FILE):
        with open(JOB_FILE, 'w', encoding='utf-8') as file:
            file.write('''Job Title: INDIAN CRICKET TEAM PLAYERS

Required Players:
Rohit Sharma,
Virat Kohli,
Shubman Gill,
KL Rahul,
Shreyas Iyer,
Suryakumar Yadav,
Hardik Pandya,
Ravindra Jadeja,
Axar Patel,
Jasprit Bumrah,
Arshdeep Singh,

Requirements:
- Strong and experienced batting lineup
- World-class fast bowlers and spinners
- Depth in all-rounders
''')


# ------------------------------
# File Reading Function
# ------------------------------
def read_file(filename):
    """Read and return file content."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read().lower()
    except FileNotFoundError:
        print(f'Error: {filename} not found.')
        return ''


# ------------------------------
# Information Extraction
# ------------------------------
def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group() if match else 'Not Found'


def extract_phone(text):
    match = re.search(r'\b\d{10}\b', text)
    return match.group() if match else 'Not Found'


def extract_players(text):
    found_players = set()
    for skill in PLAYERS:
        if skill.lower() in text:
            found_players.add(skill)
    return found_players


# ------------------------------
# Analysis Functions
# ------------------------------
def calculate_match(resume_players, job_players):
    if not job_players:
        return 0
    return (len(resume_players & job_players) / len(job_players)) * 100


def generate_report(resume_text, job_text):
    resume_players = extract_players(resume_text)
    job_players = extract_players(job_text)

    matched_players = resume_players & job_players
    missing_players = job_players - resume_players

    match_percentage = calculate_match(resume_players, job_players)

    report = []
    report.append('=' * 60)
    report.append('            AI RESUME ANALYZER REPORT')
    report.append('=' * 60)
    report.append(f'Report Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    report.append('')

    report.append(f'Candidate Email: {extract_email(resume_text)}')
    report.append(f'Candidate Phone: {extract_phone(resume_text)}')
    report.append('')

    report.append(f'Resume Match Score: {match_percentage:.2f}%')
    report.append('')

    report.append('Matched players:')
    if matched_players:
        for skill in sorted(matched_players):
            report.append(f'  ✓ {skill.title()}')
    else:
        report.append('  No matching players found.')

    report.append('')
    report.append('Missing players:')
    if missing_players:
        for skill in sorted(missing_players):
            report.append(f'  ✗ {skill.title()}')
    else:
        report.append('  No missing players. Excellent match!')

    report.append('')
    report.append('Resume players Found:')
    for skill in sorted(resume_players):
        report.append(f'  - {skill.title()}')

    report.append('')
    report.append('Recommendation:')
    if match_percentage >= 80:
        report.append('  Strong players. Highly recommended for selection.')
    elif match_percentage >= 60:
        report.append('  Good players. Recommended for further evaluation.')
    else:
        report.append('  Players needs additional players for this role.')

    report.append('=' * 60)
    return '\n'.join(report)


# ------------------------------
# Save Report
# ------------------------------
def save_report(report):
    with open(REPORT_FILE, 'w', encoding='utf-8') as file:
        file.write(report)


# ------------------------------
# Main Function
# ------------------------------
def main():
    print('Creating sample files...')
    create_sample_files()

    print('Reading files...')
    resume_text = read_file(RESUME_FILE)
    job_text = read_file(JOB_FILE)

    if not resume_text or not job_text:
        print('Unable to continue. Required files are missing.')
        return

    print('Analyzing resume...')
    report = generate_report(resume_text, job_text)

    print(report)

    save_report(report)
    print(f'\nReport saved successfully as {REPORT_FILE}')


if __name__ == '__main__':
    main()