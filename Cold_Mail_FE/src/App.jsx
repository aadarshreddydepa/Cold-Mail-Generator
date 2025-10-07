import React, { useState } from 'react';
import { Upload, Mail, Sparkles, FileText, Briefcase, Send, Download, Copy, CheckCircle, AlertCircle, Loader2 } from 'lucide-react';
import { generateEmail, parseResume } from './api';

// Renamed component to "App" to match the filename and standard practice
export default function App() {
  const [emailMode, setEmailMode] = useState('application');
  const [resumeFile, setResumeFile] = useState(null);
  const [jobUrl, setJobUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [generatedEmails, setGeneratedEmails] = useState([]);
  const [error, setError] = useState('');
  const [resumeInfo, setResumeInfo] = useState(null);

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (file) {
      setResumeFile(file);
      setError('');
      
      try {
        const result = await parseResume(file);
        if (result.success) {
          setResumeInfo({
            name: result.data.name,
            email: result.data.email,
            skills: result.data.skills.length
          });
        }
      } catch (err) {
        console.error('Error parsing resume:', err);
      }
    }
  };

  const handleGenerate = async () => {
    if (!jobUrl.trim()) {
      setError('Please enter a job posting URL');
      return;
    }

    if (emailMode === 'application' && !resumeFile) {
      setError('Please upload your resume for application emails');
      return;
    }

    setLoading(true);
    setError('');
    
    try {
      const result = await generateEmail(jobUrl, emailMode, resumeFile);
      
      if (result.success) {
        setGeneratedEmails(result.jobs);
      } else {
        setError(result.message || 'Failed to generate emails');
      }
    } catch (err) {
      setError(err.message || 'An error occurred while generating emails');
    } finally {
      setLoading(false);
    }
  };

  const copyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-black text-white">
      {/* Animated Background */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-20 w-96 h-96 bg-blue-500/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-20 right-20 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl animate-pulse delay-700"></div>
      </div>

      <div className="relative z-10 container mx-auto px-4 py-8 max-w-7xl">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-3 mb-4">
            <div className="p-3 bg-gradient-to-br from-blue-500/20 to-purple-500/20 rounded-2xl backdrop-blur-xl border border-white/10">
              <Sparkles className="w-8 h-8 text-blue-400" />
            </div>
            <h1 className="text-5xl font-bold bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">
              Smart Email Generator
            </h1>
          </div>
          <p className="text-gray-400 text-lg font-light">
            Generate professional emails powered by AI • Upload resume for personalized applications
          </p>
        </div>

        {/* Main Content */}
        <div className="grid lg:grid-cols-3 gap-6">
          {/* Sidebar Configuration */}
          <div className="lg:col-span-1">
            <div className="bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 p-6 shadow-2xl">
              <h2 className="text-xl font-semibold mb-6 flex items-center gap-2">
                <FileText className="w-5 h-5 text-blue-400" />
                Configuration
              </h2>

              {/* Mode Selection */}
              <div className="mb-6">
                <label className="text-sm text-gray-400 mb-3 block">Email Type</label>
                <div className="space-y-3">
                  <button
                    onClick={() => setEmailMode('application')}
                    className={`w-full p-4 rounded-xl border transition-all duration-300 ${
                      emailMode === 'application'
                        ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border-blue-500/50 shadow-lg shadow-blue-500/20'
                        : 'bg-white/5 border-white/10 hover:border-white/20'
                    }`}
                  >
                    <div className="flex items-center gap-3">
                      <Mail className="w-5 h-5" />
                      <div className="text-left">
                        <div className="font-medium">Job Application</div>
                        <div className="text-xs text-gray-400">With Resume Upload</div>
                      </div>
                    </div>
                  </button>

                  <button
                    onClick={() => setEmailMode('cold')}
                    className={`w-full p-4 rounded-xl border transition-all duration-300 ${
                      emailMode === 'cold'
                        ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border-blue-500/50 shadow-lg shadow-blue-500/20'
                        : 'bg-white/5 border-white/10 hover:border-white/20'
                    }`}
                  >
                    <div className="flex items-center gap-3">
                      <Briefcase className="w-5 h-5" />
                      <div className="text-left">
                        <div className="font-medium">Cold Email</div>
                        <div className="text-xs text-gray-400">Portfolio-based</div>
                      </div>
                    </div>
                  </button>
                </div>
              </div>

              {/* Resume Upload */}
              {emailMode === 'application' && (
                <div className="mb-6">
                  <label className="text-sm text-gray-400 mb-3 block">Upload Resume</label>
                  <div className="relative">
                    <input
                      type="file"
                      accept=".pdf,.txt"
                      onChange={handleFileUpload}
                      className="hidden"
                      id="resume-upload"
                    />
                    <label
                      htmlFor="resume-upload"
                      className="flex flex-col items-center justify-center p-6 border-2 border-dashed border-white/20 rounded-xl cursor-pointer hover:border-blue-500/50 hover:bg-white/5 transition-all duration-300"
                    >
                      <Upload className="w-8 h-8 text-gray-400 mb-2" />
                      <span className="text-sm text-gray-400">
                        {resumeFile ? resumeFile.name : 'Click to upload PDF or TXT'}
                      </span>
                    </label>
                  </div>
                  {resumeFile && (
                    <div className="mt-4 p-3 bg-green-500/10 border border-green-500/30 rounded-lg">
                      <div className="flex items-center gap-2 text-green-400 text-sm">
                        <CheckCircle className="w-4 h-4" />
                        Resume uploaded successfully
                      </div>
                    </div>
                  )}
                </div>
              )}

              {/* Resume Info Preview */}
              {resumeInfo && (
                <div className="p-4 bg-gradient-to-br from-blue-500/10 to-purple-500/10 rounded-xl border border-white/10">
                  <h3 className="text-sm font-semibold mb-2 text-blue-400">Extracted Info</h3>
                  <div className="space-y-1 text-sm">
                    <div className="text-gray-300">Name: {resumeInfo.name}</div>
                    <div className="text-gray-300">Email: {resumeInfo.email}</div>
                    <div className="text-gray-300">Skills: {resumeInfo.skills} detected</div>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Main Panel */}
          <div className="lg:col-span-2 space-y-6">
            {/* Input Section */}
            <div className="bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 p-6 shadow-2xl">
              <label className="text-sm text-gray-400 mb-3 block">Job Posting URL</label>
              <div className="flex gap-3">
                <input
                  type="url"
                  value={jobUrl}
                  onChange={(e) => setJobUrl(e.target.value)}
                  placeholder="https://jobs.company.com/job/12345"
                  className="flex-1 px-4 py-3 bg-white/5 border border-white/10 rounded-xl focus:outline-none focus:border-blue-500/50 focus:ring-2 focus:ring-blue-500/20 transition-all"
                />
                <button
                  onClick={handleGenerate}
                  disabled={loading}
                  className="px-8 py-3 bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 rounded-xl font-medium shadow-lg shadow-blue-500/25 hover:shadow-blue-500/40 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
                >
                  {loading ? (
                    <>
                      <Loader2 className="w-5 h-5 animate-spin" />
                      Generating...
                    </>
                  ) : (
                    <>
                      <Send className="w-5 h-5" />
                      Generate
                    </>
                  )}
                </button>
              </div>

              {error && (
                <div className="mt-4 p-3 bg-red-500/10 border border-red-500/30 rounded-lg flex items-center gap-2 text-red-400 text-sm">
                  <AlertCircle className="w-4 h-4" />
                  {error}
                </div>
              )}
            </div>

            {/* Generated Emails */}
            {generatedEmails.map((item, idx) => (
              <div key={idx} className="bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 overflow-hidden shadow-2xl">
                <div className="p-6 border-b border-white/10 bg-gradient-to-r from-blue-500/10 to-purple-500/10">
                  <h3 className="text-xl font-semibold flex items-center gap-2">
                    <Mail className="w-5 h-5 text-blue-400" />
                    {item.role}
                  </h3>
                </div>

                <div className="p-6">
                  <div className="bg-black/30 rounded-xl p-6 font-mono text-sm leading-relaxed border border-white/5">
                    <pre className="whitespace-pre-wrap text-gray-300">{item.email}</pre>
                  </div>

                  <div className="flex gap-3 mt-4">
                    <button
                      onClick={() => copyToClipboard(item.email)}
                      className="flex-1 px-4 py-3 bg-white/10 hover:bg-white/15 rounded-xl border border-white/10 hover:border-white/20 transition-all flex items-center justify-center gap-2"
                    >
                      <Copy className="w-4 h-4" />
                      Copy to Clipboard
                    </button>
                    <button className="flex-1 px-4 py-3 bg-gradient-to-r from-blue-500/20 to-purple-500/20 hover:from-blue-500/30 hover:to-purple-500/30 rounded-xl border border-blue-500/30 hover:border-blue-500/50 transition-all flex items-center justify-center gap-2">
                      <Download className="w-4 h-4" />
                      Download
                    </button>
                  </div>
                </div>
              </div>
            ))}

            {/* Empty State */}
            {generatedEmails.length === 0 && !loading && (
              <div className="bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 p-12 text-center">
                <div className="inline-flex p-4 bg-gradient-to-br from-blue-500/20 to-purple-500/20 rounded-2xl mb-4">
                  <Mail className="w-12 h-12 text-gray-400" />
                </div>
                <h3 className="text-xl font-semibold mb-2 text-gray-300">No emails generated yet</h3>
                <p className="text-gray-500">
                  Enter a job URL and click Generate to create your email
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        * {
          font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        @keyframes pulse {
          0%, 100% {
            opacity: 0.3;
          }
          50% {
            opacity: 0.6;
          }
        }
        
        .animate-pulse {
          animation: pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite;
        }
        
        .delay-700 {
          animation-delay: 700ms;
        }
      `}</style>
    </div>
  );
}