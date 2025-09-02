#!/usr/bin/env python
import sys
import warnings
from docx import Document
from cv_optimiser.crew import CvOptimiser

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def get_word_doc(file_path: str) -> str:
    """Reads a Word document and returns all text as a string."""
    document = Document(file_path)
    return "\n".join([p.text for p in document.paragraphs])

def get_job_description() -> str:
    """Prompt user to paste job description in terminal."""
    print("Paste the job description below (Press Ctrl+D (Mac/Linux) or Ctrl+Z (Windows) when done typing, then Enter to finish):\n")
    return sys.stdin.read().strip()

def run():
    job_desc = get_job_description()
    inputs = {
        'Job_description': job_desc,
        'CV': get_word_doc("C:/Users/USER/Downloads/YOUR_CV_NAME.docx") # Add the path to your cv here
    }
    try:
        optimiser = CvOptimiser()
        optimiser.job_description = job_desc  # store it
        optimiser.crew().kickoff(inputs=inputs)    
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def train():
    job_desc = get_job_description()
    inputs = {
        'Job_description': job_desc,
        'CV': get_word_doc("C:/Users/USER/Downloads/YOUR_CV_NAME.docx") # Add the path to your cv here
    }
    try:
        CvOptimiser().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    try:
        CvOptimiser().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    job_desc = get_job_description()
    inputs = {
        'Job_description': job_desc,
        'CV': get_word_doc("C:/Users/USER/Downloads/YOUR_CV_NAME.docx") # Add the path to your cv here
    }
    try:
        CvOptimiser().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
