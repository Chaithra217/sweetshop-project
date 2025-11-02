import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import RegisterForm from "./components/RegisterForm";
import LoginForm from "./components/LoginForm";
import SweetList from "./components/SweetList";
import Navbar from "./components/Navbar";
import AdminDashboard from "./pages/AdminDashboard"; // ✅ Added import
import Dashboard from "./pages/Dashboard"; 

function App() {
  return (
    <Router>
      <div style={{ fontFamily: "Arial, sans-serif" }}>
        <Navbar />
        <div style={{ padding: "20px" }}>
          <h1>🍬 Welcome to Sweet Shop Dashboard</h1>
          <Routes>
            <Route path="/" element={<SweetList />} />
            <Route path="/register" element={<RegisterForm />} />
            <Route
              path="/login"
              element={<LoginForm onLogin={() => window.location.reload()} />}
            />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/admin" element={<AdminDashboard />} /> {/* ✅ Added Admin route */}
          </Routes>
        </div>
      </div>
    </Router>
  );
}

export default App;
