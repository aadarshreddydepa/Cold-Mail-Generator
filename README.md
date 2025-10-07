# 🚀 Smart Email Generator - React + FastAPI

A modern, professional email generator with glassmorphism UI design in silver and black tones. Generate personalized job application emails or portfolio-based cold emails using AI.

## ✨ Features

- 🎨 **Modern Glassmorphism UI** - Sleek silver/black design with glossy effects
- 📄 **Resume Upload** - Automatic extraction of personal info and links
- 🔗 **Link Validation** - Extracts and validates LinkedIn/GitHub URLs
- 🤖 **AI-Powered** - Uses LLaMA 3.1 via Groq for email generation
- 💼 **Dual Mode** - Job applications or cold emails
- 📱 **Fully Responsive** - Works on all devices

## 🏗️ Project Structure

```
smart-email-generator/
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── api.js           # API service
│   │   └── main.jsx         # Entry point
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── backend/
│   ├── main.py              # FastAPI server
│   ├── chains.py            # LLM chains
│   ├── resume_parser.py     # Resume parser with link extraction
│   ├── portfolio.py         # Portfolio management
│   ├── utils.py             # Utilities
│   └── requirements.txt
└── README.md
```

## 🛠️ Setup Instructions

### Backend Setup

1. **Create virtual environment:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Create `.env` file:**
```bash
GROQ_API_KEY=your_groq_api_key_here
```

4. **Create portfolio CSV** (if using cold email mode):
Create `app/resource/my_portfolio.csv`:
```csv
Techstack,Links
"Python, Machine Learning, TensorFlow",https://github.com/project1
"React, Node.js, MongoDB",https://github.com/project2
"AWS, Docker, Kubernetes",https://github.com/project3
```

5. **Run backend:**
```bash
python main.py
# Server runs on http://localhost:8000
```

### Frontend Setup

1. **Navigate to frontend:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Create necessary config files:**

**vite.config.js:**
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000
  }
})
```

**tailwind.config.js:**
```javascript
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

**postcss.config.js:**
```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

**src/index.css:**
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

**src/main.jsx:**
```javascript
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

**index.html:**
```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Smart Email Generator</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

4. **Run frontend:**
```bash
npm run dev
# App runs on http://localhost:3000
```

## 🎯 Usage

1. **Start both servers:**
   - Backend: `python main.py` (port 8000)
   - Frontend: `npm run dev` (port 3000)

2. **Choose mode:**
   - **Job Application** - Upload resume and generate personalized emails
   - **Cold Email** - Use portfolio database for business emails

3. **Generate emails:**
   - Enter job posting URL
   - Click "Generate"
   - Download or copy generated email

## 🔑 Key Features Explained

### Enhanced Link Extraction
The resume parser now:
- Extracts LinkedIn and GitHub URLs from hyperlinks
- Validates URL formats
- Includes validated links in email signatures
- Works with both plain text and hyperlinked resumes

### API Endpoints

- `POST /api/generate-email` - Generate emails
  - Parameters: `job_url`, `email_mode`, `resume` (optional file)
  
- `POST /api/parse-resume` - Parse resume
  - Parameters: `resume` (file)

## 🎨 Design Features

- **Glassmorphism Effect** - Frosted glass UI elements
- **Gradient Animations** - Smooth animated backgrounds
- **Inter Font** - Professional Google Font
- **Responsive Design** - Mobile-first approach
- **Dark Theme** - Easy on the eyes

## 📦 Dependencies

### Frontend
- React 18
- Vite
- TailwindCSS
- Lucide Icons
- Axios

### Backend
- FastAPI
- LangChain
- Groq (LLaMA 3.1)
- ChromaDB
- PyPDF2
- BeautifulSoup4

## 🚀 Deployment

### Backend (Railway/Render)
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

### Frontend (Vercel/Netlify)
```bash
npm run build
# Deploy the 'dist' folder
```

## 📝 License

MIT License - feel free to use for personal or commercial projects!

## 💡 Tips

- Use high-quality resumes with clear formatting
- Include LinkedIn/GitHub URLs in your resume
- Provide detailed job URLs for better results
- Keep portfolio CSV updated for cold emails

## 🐛 Troubleshooting

**CORS Error:** Ensure backend CORS settings include your frontend URL

**Module not found:** Run `pip install -r requirements.txt` again

**Resume parsing fails:** Check PDF format, try converting to text

**API key error:** Verify GROQ_API_KEY in `.env` file

---

Made with ❤️ using React + FastAPI