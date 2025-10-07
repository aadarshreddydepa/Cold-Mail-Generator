from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import os
from dotenv import load_dotenv

from chains import Chain
from portfolio import Portfolio
from resume_parser import ResumeParser
from utils import clean_text
from langchain_community.document_loaders import WebBaseLoader

load_dotenv()

app = FastAPI(title="Smart Email Generator API")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
chain = Chain()
portfolio = Portfolio()

class EmailRequest(BaseModel):
    job_url: str
    email_mode: str  # 'application' or 'cold'

class EmailResponse(BaseModel):
    success: bool
    jobs: List[dict]
    message: Optional[str] = None

class ResumeInfo(BaseModel):
    name: str
    email: str
    phone: str
    linkedin: str
    github: str
    skills: List[str]
    summary: str

@app.get("/")
async def root():
    return {"message": "Smart Email Generator API", "status": "running"}

@app.post("/api/generate-email")
async def generate_email(
    job_url: str = Form(...),
    email_mode: str = Form(...),
    resume: Optional[UploadFile] = File(None)
):
    """
    Generate email based on job URL and optional resume
    """
    try:
        # Validate inputs
        if not job_url.strip():
            raise HTTPException(status_code=400, detail="Job URL is required")
        
        if email_mode == 'application' and not resume:
            raise HTTPException(status_code=400, detail="Resume is required for application emails")
        
        # Load and parse job posting
        try:
            loader = WebBaseLoader([job_url])
            page_data = loader.load()
            
            if not page_data:
                raise HTTPException(status_code=400, detail="Could not load content from URL")
            
            job_data = clean_text(page_data[0].page_content)
            
            if not job_data:
                raise HTTPException(status_code=400, detail="No content found after cleaning")
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Error loading job posting: {str(e)}")
        
        # Extract job details
        jobs = chain.extract_jobs(job_data)
        
        if not jobs:
            raise HTTPException(status_code=404, detail="No job postings found in URL")
        
        # Generate emails based on mode
        result_jobs = []
        
        if email_mode == 'application' and resume:
            # Parse resume
            resume_content = await resume.read()
            
            # Save temporarily
            temp_file_path = f"/tmp/{resume.filename}"
            with open(temp_file_path, "wb") as f:
                f.write(resume_content)
            
            # Parse resume with improved link extraction
            resume_parser = ResumeParser(temp_file_path)
            resume_data = resume_parser.extract_resume_info()
            
            # Clean up temp file
            os.remove(temp_file_path)
            
            # Generate application emails
            for job in jobs:
                email = chain.write_application_email(job, resume_data)
                result_jobs.append({
                    "role": job.get("role", "Unknown Role"),
                    "experience": job.get("experience", "Not specified"),
                    "skills": job.get("skills", []),
                    "description": job.get("description", ""),
                    "email": email,
                    "resume_info": {
                        "name": resume_data.get("name", ""),
                        "email": resume_data.get("email", ""),
                        "matched_skills": len(set(job.get("skills", [])) & set(resume_data.get("skills", [])))
                    }
                })
        else:
            # Load portfolio and generate cold emails
            portfolio.load_portfolio()
            
            for job in jobs:
                skills = job.get('skills', [])
                links = portfolio.query_links(skills)
                email = chain.write_cold_email(job, links)
                
                result_jobs.append({
                    "role": job.get("role", "Unknown Role"),
                    "experience": job.get("experience", "Not specified"),
                    "skills": job.get("skills", []),
                    "description": job.get("description", ""),
                    "email": email
                })
        
        return {
            "success": True,
            "jobs": result_jobs,
            "message": f"Generated {len(result_jobs)} email(s) successfully"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post("/api/parse-resume")
async def parse_resume(resume: UploadFile = File(...)):
    """
    Parse resume and return extracted information
    """
    try:
        # Read and save temporarily
        resume_content = await resume.read()
        temp_file_path = f"/tmp/{resume.filename}"
        
        with open(temp_file_path, "wb") as f:
            f.write(resume_content)
        
        # Parse resume
        resume_parser = ResumeParser(temp_file_path)
        resume_data = resume_parser.extract_resume_info()
        
        # Clean up
        os.remove(temp_file_path)
        
        return {
            "success": True,
            "data": resume_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing resume: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)