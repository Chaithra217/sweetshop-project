// src/components/Navbar.js
import React from "react";
import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav
      style={{
        padding: "12px 24px",
        background: "linear-gradient(90deg, #ff8ba7, #ffb3b3)",
        display: "flex",
        alignItems: "center",
        justifyContent: "space-between",
        boxShadow: "0 2px 5px rgba(0,0,0,0.1)",
      }}
    >
      <h2 style={{ margin: 0, color: "#fff" }}>🍭 Sweet Shop</h2>
      <div>
        <Link to="/" style={linkStyle}>🏠 Dashboard</Link>
        <Link to="/sweets" style={linkStyle}>🍬 Sweets</Link>
        <Link to="/login" style={linkStyle}>🔑 Login</Link>
        <Link to="/register" style={linkStyle}>📝 Register</Link>
        <Link to="/admin" style={linkStyle}>⚙️ Admin</Link>
      </div>
    </nav>
  );
}

const linkStyle = {
  margin: "0 12px",
  textDecoration: "none",
  color: "#fff",
  fontWeight: "bold",
};
