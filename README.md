# CV Optimiser 

An AI-powered CV tailoring tool built with [CrewAI](https://github.com/joaomdmoura/crewai).  
This project automatically rewrites, optimises, and proofreads a CV to match a given job description, then exports a polished Word document in a professional format.

## Key Features
- Tailors CV content to specific job descriptions  
- Ensures ATS-friendly formatting for recruiter systems  
- Proofreads grammar and tone for professionalism  
- Export output as a word file ready to submit. 

## Project Structure
.
├── src/cv_optimiser/ # Main CrewAI agents, tasks, crew definition
├── tests/ # Unit tests
├── .venv/ # Virtual environment (ignored in git)
├── .env # Environment variables (ignored in git)
├── .gitignore # Git ignore rules
├── pyproject.toml # Dependencies & project config
├── readme.md # Project documentation
└── example files (.docx, .txt) # Sample CVs and job descriptions

## Installation

Clone the repository:
git clone https://github.com/Moona7/cv-optimiser.git
cd cv-optimiser

Create and activate a virtual environment:
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows

Install and Setup CrewAI and uv using the information provided here: https://docs.crewai.com/en/installation 

## Usage

Run the optimiser:

Type "crewai run" into the terminal and edit the path to your cv.docx file in the main.py file.

Paste your job description into the terminal.

The CV is automatically: Tailored (keywords and role-specific adjustments), Optimised (ATS-friendly and structured), Proofread (grammar, clarity, tone).

The final polished CV is saved as:

Your_Name_Company_CV.docx

## Workflow
This project runs tasks sequentially:

- The CV Tailoring Agent rewrites the CV against the job description

- ATS Optimiser Agent ensures clean ATS-compliant structure

- Proofreader Agent gives the final polish and formatting, saves the document

Each step uses the output of the previous one.


## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss improvements.

