// src/components/LoginForm.js
import React, { useState } from "react";
import api from "../api/api";
import { useNavigate } from "react-router-dom";

export default function LoginForm() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append("username", username);
    formData.append("password", password);

    try {
      const res = await api.post("/auth/login", formData);
      localStorage.setItem("token", res.data.access_token);

      // ✅ Get user info (check if admin)
      const userRes = await api.get("/sweets"); // Quick test call — if it fails for admin, handle below
      // Normally you’d have a /me endpoint to know user role,
      // but here let's assume you store it manually during login.

      // Example: If you have is_admin stored somewhere (e.g., backend response)
      // if (res.data.is_admin) navigate("/admin");
      // else navigate("/dashboard");

      alert("Login successful!");
      navigate("/dashboard"); // Default redirect
    } catch (err) {
      setError("Invalid username or password");
    }
  };

  return (
    <div className="form-container">
      <h2>Login</h2>
      {error && <p style={{ color: "red" }}>{error}</p>}
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          required
        />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        <button type="submit">Login</button>
      </form>
    </div>
  );
}
