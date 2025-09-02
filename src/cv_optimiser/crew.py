from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import DOCXSearchTool, FileReadTool, FileWriterTool
from typing import List
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.enum.text import WD_LINE_SPACING
import re

def extract_company_name(job_description: str) -> str:
    """Extracts a simple company name from job description text."""
    # Look for "About <Company>" or the first capitalised word
    match = re.search(r"About\s+([A-Z][A-Za-z0-9&\-\s]+)", job_description) #This can be customised to your liking.
    if match:
        return match.group(1).strip().split()[0]  # Take first word after "About"
    # Fallback: generic
    return "Company"

def save_final_docx(text: str, filepath: str):
    doc = Document()

    # --- Set default font for the whole document ---
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    font.size = Pt(9)

    # Adjust line spacing globally
    style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    # Heading 1 style
    h1 = doc.styles['Heading 1']
    h1.font.name = 'Times New Roman'
    h1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    h1.font.size = Pt(12)

    # Track line count to treat first 2 lines differently (name + contact)
    line_count = 0

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue

        # First two lines = name/contact → keep single spacing but bigger font
        if line_count < 2:
            para = doc.add_paragraph(line)
            run = para.runs[0]
            run.font.name = 'Times New Roman'
            para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            run.font.size = Pt(12)  # Slightly bigger for emphasis
            line_count += 1
            continue

        # Section Headings
        if line.isupper():
            doc.add_heading(line, level=1)

        elif line.startswith("**") and line.endswith("**"):
            heading_text = line.strip("*")
            doc.add_heading(heading_text, level=1)

        elif line.startswith("- "):
            doc.add_paragraph(line[2:].strip(), style="List Bullet")

        else:
            para = doc.add_paragraph()
            run = para.add_run(line)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(9)
            para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    # Save
    doc.save(filepath)

@CrewBase
class CvOptimiser():
    """CvOptimiser crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def CV_tailoring_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['CV_tailoring_agent'], # type: ignore[index]
            verbose=False,
            tools= [DOCXSearchTool(), FileReadTool(), FileWriterTool()]
        )

    @agent
    def ATS_Human_Optimiser_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['ATS_Human_Optimiser_agent'], # type: ignore[index]
            verbose=False,
            tools= [FileReadTool(), FileWriterTool()]
        )
    
    @agent
    def Proofreader_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['Proofreader_agent'], # type: ignore[index]
            verbose=False,
            tools= [FileReadTool(), FileWriterTool()]
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def CV_tailoring(self) -> Task:
        return Task(
            config=self.tasks_config['CV_tailoring'], # type: ignore[index]
            expected_output= "Tailored_CV.txt"
            
        )

    @task
    def ATS_Human_Optimisation(self) -> Task:
        return Task(
            config=self.tasks_config['ATS_Human_Optimisation'], # type: ignore[index]
            expected_output= "Optimsed_CV.txt"
            
        )
    
    @task
    def Proofreading(self) -> Task:
        return Task(
            config=self.tasks_config['Proofreading'], # type: ignore[index]
            callback=self.save_proofread_docx
        )
    
    def save_proofread_docx(self, task_result):
        # pull job_description that we stored in main.py
        job_description = getattr(self, "job_description", "")
        company_name = extract_company_name(job_description)
        company_name = re.sub(r"[^A-Za-z0-9]", "_", company_name)

        output_path = f"C:/Users/User/Documents/Your_Name{company_name}_CV.docx" #Edit this and add path you will like the proofread cv to be stored
        save_final_docx(str(task_result), output_path)
        print(f"Final polished CV saved at {output_path}")

        

    @crew
    def crew(self) -> Crew:
        """Creates the CvOptimiser crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=False,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )

