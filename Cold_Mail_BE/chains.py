import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()

class Chain:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
            
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=api_key,
            model="llama-3.3-70b-versatile"
        )

    def extract_jobs(self, cleaned_text):
        """Extract job information from scraped text"""
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            ### INSTRUCTION:
            The scraped text is from the career's page of a website.
            Your job is to extract the job postings and return them in JSON format containing the following keys: `role`, `experience`, `skills` and `description`.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page_data": cleaned_text})
        
        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse jobs.")
        
        return res if isinstance(res, list) else [res]

    def write_cold_email(self, job, links):
        """Write a cold email using portfolio links (original functionality)"""
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are Mohan, a business development executive at AtliQ. AtliQ is an AI & Software Consulting company dedicated to facilitating
            the seamless integration of business processes through automated tools. 
            Over our experience, we have empowered numerous enterprises with tailored solutions, fostering scalability, 
            process optimization, cost reduction, and heightened overall efficiency. 
            Your job is to write a cold email to the client regarding the job mentioned above describing the capability of AtliQ 
            in fulfilling their needs.
            Also add the most relevant ones from the following links to showcase Atliq's portfolio: {link_list}
            Remember you are Mohan, BDE at AtliQ. 
            Do not provide a preamble.
            ### EMAIL (NO PREAMBLE):

            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({"job_description": str(job), "link_list": links})
        return res.content

    def write_application_email(self, job, resume_data):
        """Write a job application email using candidate's resume data"""
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### CANDIDATE INFORMATION:
            Name: {name}
            Email: {email}
            Phone: {phone}
            LinkedIn: {linkedin}
            GitHub: {github}
            
            Summary: {summary}
            
            Skills: {skills}
            
            Projects: {projects}
            
            Education: {education}
            
            Achievements: {achievements}

            ### INSTRUCTION:
            You are writing a job application email on behalf of {name}. 
            
            Write a professional and compelling email to the hiring manager for the job position mentioned above.
            
            The email should:
            1. Start with a strong, attention-grabbing opening line
            2. Express genuine interest in the specific role and company
            3. Highlight 2-3 most relevant skills/experiences that directly match the job requirements
            4. Mention 1-2 specific projects that demonstrate expertise relevant to this position
            5. Show enthusiasm and explain why you're a great fit
            6. Include a clear call-to-action (requesting an interview or discussion)
            7. Keep it concise (250-350 words)
            8. Professional yet personable tone
            9. Sign off with the candidate's name and contact information
            
            Important Guidelines:
            - Focus on VALUE you can bring to the company, not just listing credentials
            - Use specific examples and quantify achievements when possible
            - Match your language to the job description's tone
            - Show you've researched the company (if company name is mentioned)
            - Be confident but not arrogant
            - Make every sentence count - no fluff
            
            Do not include a subject line. Start directly with the greeting and email body.
            
            ### EMAIL (NO PREAMBLE):

            """
        )
        chain_email = prompt_email | self.llm
        res = chain_email.invoke({
            "job_description": str(job),
            "name": resume_data.get("name", "Candidate"),
            "email": resume_data.get("email", ""),
            "phone": resume_data.get("phone", ""),
            "linkedin": resume_data.get("linkedin", ""),
            "github": resume_data.get("github", ""),
            "summary": resume_data.get("summary", ""),
            "skills": ", ".join(resume_data.get("skills", [])),
            "projects": resume_data.get("projects", ""),
            "education": resume_data.get("education", ""),
            "achievements": resume_data.get("achievements", "")
        })
        return res.content

if __name__ == "__main__":
    print(os.getenv("GROQ_API_KEY"))