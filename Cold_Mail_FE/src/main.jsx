import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App.jsx'; // Changed to import the App component
import './index.css';     // Import the new CSS file for Tailwind

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);