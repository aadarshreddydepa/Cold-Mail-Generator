import re
import PyPDF2
import io

class ResumeParser:
    def __init__(self, file_path):
        """
        Initialize parser with file path instead of uploaded file object
        """
        self.file_path = file_path
        self.text = self._extract_text()
    
    def _extract_text(self):
        """Extract text from file (PDF or TXT)"""
        if self.file_path.endswith('.pdf'):
            return self._extract_from_pdf()
        elif self.file_path.endswith('.txt'):
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            raise ValueError("Unsupported file type. Use PDF or TXT")
    
    def _extract_from_pdf(self):
        """Extract text from PDF file"""
        with open(self.file_path, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    
    def extract_resume_info(self):
        """Extract structured information from resume text"""
        info = {
            "name": self._extract_name(),
            "email": self._extract_email(),
            "phone": self._extract_phone(),
            "linkedin": self._extract_linkedin_with_validation(),
            "github": self._extract_github_with_validation(),
            "skills": self._extract_skills(),
            "summary": self._extract_summary(),
            "projects": self._extract_projects(),
            "education": self._extract_education(),
            "achievements": self._extract_achievements()
        }
        return info
    
    def _extract_name(self):
        """Extract name (usually first line of resume)"""
        lines = self.text.split('\n')
        for line in lines[:5]:
            line = line.strip()
            if line and len(line) < 50 and not any(char.isdigit() for char in line):
                if len(line.split()) >= 2 and len(line.split()) <= 5:
                    return line
        return "Candidate"
    
    def _extract_email(self):
        """Extract email address"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        matches = re.findall(email_pattern, self.text)
        return matches[0] if matches else ""
    
    def _extract_phone(self):
        """Extract phone number"""
        phone_pattern = r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]'
        matches = re.findall(phone_pattern, self.text)
        return matches[0].strip() if matches else ""
    
    def _extract_linkedin_with_validation(self):
        """
        Extract and validate LinkedIn URL from resume
        Handles both full URLs and hyperlinked text
        """
        # Pattern 1: Full LinkedIn URLs
        linkedin_url_pattern = r'(?:https?://)?(?:www\.)?linkedin\.com/in/[\w\-]+'
        matches = re.findall(linkedin_url_pattern, self.text, re.IGNORECASE)
        
        if matches:
            url = matches[0]
            # Ensure URL has https://
            if not url.startswith('http'):
                url = 'https://' + url
            # Validate URL format
            if self._validate_url(url):
                return url
        
        # Pattern 2: Look for "LinkedIn" text near URLs or usernames
        lines = self.text.split('\n')
        for i, line in enumerate(lines):
            if 'linkedin' in line.lower():
                # Check nearby lines for URLs
                context = ' '.join(lines[max(0, i-1):min(len(lines), i+2)])
                url_matches = re.findall(linkedin_url_pattern, context, re.IGNORECASE)
                if url_matches:
                    url = url_matches[0]
                    if not url.startswith('http'):
                        url = 'https://' + url
                    if self._validate_url(url):
                        return url
        
        return ""
    
    def _extract_github_with_validation(self):
        """
        Extract and validate GitHub URL from resume
        Handles both full URLs and hyperlinked text
        """
        # Pattern 1: Full GitHub URLs
        github_url_pattern = r'(?:https?://)?(?:www\.)?github\.com/[\w\-]+'
        matches = re.findall(github_url_pattern, self.text, re.IGNORECASE)
        
        if matches:
            url = matches[0]
            # Ensure URL has https://
            if not url.startswith('http'):
                url = 'https://' + url
            # Validate URL format
            if self._validate_url(url):
                return url
        
        # Pattern 2: Look for "GitHub" text near URLs or usernames
        lines = self.text.split('\n')
        for i, line in enumerate(lines):
            if 'github' in line.lower():
                # Check nearby lines for URLs
                context = ' '.join(lines[max(0, i-1):min(len(lines), i+2)])
                url_matches = re.findall(github_url_pattern, context, re.IGNORECASE)
                if url_matches:
                    url = url_matches[0]
                    if not url.startswith('http'):
                        url = 'https://' + url
                    if self._validate_url(url):
                        return url
        
        return ""
    
    def _validate_url(self, url):
        """
        Basic URL validation
        """
        url_pattern = r'^https?://(?:www\.)?[\w\-]+\.[\w\-]+(?:/[\w\-]*)*$'
        return bool(re.match(url_pattern, url))
    
    def _extract_skills(self):
        """Extract technical skills"""
        skills_keywords = [
            'python', 'java', 'javascript', 'typescript', 'react', 'node.js', 'nodejs',
            'html', 'css', 'sql', 'mongodb', 'postgresql', 'mysql', 'aws', 'azure',
            'docker', 'kubernetes', 'git', 'machine learning', 'ml', 'ai', 'deep learning',
            'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy', 'flask', 'django',
            'fastapi', 'rest api', 'graphql', 'redis', 'elasticsearch', 'kafka',
            'c++', 'c#', 'go', 'rust', 'ruby', 'php', 'swift', 'kotlin', 'android',
            'ios', 'react native', 'flutter', 'vue.js', 'angular', 'express.js',
            'spring boot', 'data structures', 'algorithms', 'oop', 'linux', 'transformers',
            'nlp', 'computer vision', 'knn', 'neural networks', 'aws ec2', 'aws s3'
        ]
        
        found_skills = []
        text_lower = self.text.lower()
        
        for skill in skills_keywords:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return list(set(found_skills))
    
    def _extract_summary(self):
        """Extract professional summary"""
        summary_keywords = ['summary', 'objective', 'about', 'profile']
        lines = self.text.split('\n')
        
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in summary_keywords):
                summary_lines = []
                for j in range(i+1, min(i+6, len(lines))):
                    if lines[j].strip() and not any(header in lines[j].lower() 
                                                    for header in ['experience', 'education', 'project', 'skill']):
                        summary_lines.append(lines[j].strip())
                    elif len(summary_lines) > 0:
                        break
                return ' '.join(summary_lines)
        
        for line in lines[:10]:
            if len(line.strip()) > 100:
                return line.strip()[:300]
        
        return "Aspiring professional with strong technical skills and passion for innovation"
    
    def _extract_projects(self):
        """Extract project descriptions"""
        project_section = ""
        lines = self.text.split('\n')
        in_project_section = False
        
        for i, line in enumerate(lines):
            if 'project' in line.lower() and len(line.strip()) < 30:
                in_project_section = True
                continue
            
            if in_project_section:
                if any(header in line.lower() for header in ['education', 'experience', 'achievement', 'certification', 'skill']):
                    break
                project_section += line + " "
        
        return project_section.strip()[:800] if project_section else "Multiple projects in software development and machine learning"
    
    def _extract_education(self):
        """Extract education information"""
        education_section = ""
        lines = self.text.split('\n')
        in_education_section = False
        
        for i, line in enumerate(lines):
            if 'education' in line.lower() and len(line.strip()) < 30:
                in_education_section = True
                continue
            
            if in_education_section:
                if any(header in line.lower() for header in ['project', 'experience', 'achievement', 'certification', 'skill']):
                    break
                education_section += line + " "
        
        return education_section.strip()[:400] if education_section else "Relevant degree in Computer Science or related field"
    
    def _extract_achievements(self):
        """Extract achievements and certifications"""
        achievements_section = ""
        lines = self.text.split('\n')
        in_achievements_section = False
        
        for i, line in enumerate(lines):
            if any(keyword in line.lower() for keyword in ['achievement', 'certification', 'award', 'honor']):
                if len(line.strip()) < 30:
                    in_achievements_section = True
                    continue
            
            if in_achievements_section:
                if any(header in line.lower() for header in ['project', 'experience', 'education', 'skill']):
                    break
                achievements_section += line + " "
        
        return achievements_section.strip()[:400] if achievements_section else ""