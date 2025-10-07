import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data',
  },
});

export const generateEmail = async (jobUrl, emailMode, resumeFile = null) => {
  const formData = new FormData();
  formData.append('job_url', jobUrl);
  formData.append('email_mode', emailMode);
  
  if (resumeFile) {
    formData.append('resume', resumeFile);
  }

  try {
    const response = await api.post('/api/generate-email', formData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to generate email');
  }
};

export const parseResume = async (resumeFile) => {
  const formData = new FormData();
  formData.append('resume', resumeFile);

  try {
    const response = await api.post('/api/parse-resume', formData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to parse resume');
  }
};

export default api;