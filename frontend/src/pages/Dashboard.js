import React, { useEffect, useState } from "react";
import api from "../api/api";
import "./Dashboard.css";

const Dashboard = () => {
  const [sweets, setSweets] = useState([]);
  const [stats, setStats] = useState({
    totalRevenue: 0,
    totalSweets: 0,
    lowStock: 0,
  });

  const loadSweets = async () => {
    try {
      const res = await api.get("/sweets");
      setSweets(res.data);

      // Fake stats for demo (replace later with backend values)
      const totalRevenue = res.data.reduce((sum, s) => sum + s.price * s.quantity, 0);
      const lowStock = res.data.filter((s) => s.quantity < 5).length;

      setStats({
        totalRevenue,
        totalSweets: res.data.length,
        lowStock,
      });
    } catch (err) {
      console.error("Error loading sweets:", err);
    }
  };

  useEffect(() => {
    loadSweets();
  }, []);

  return (
    <div className="dashboard-container">
      <h1>🍬 Welcome to Sweet Shop Dashboard</h1>

      {/* --- Stats Cards --- */}
      <div className="stats-grid">
        <div className="card">
          <h3>💰 Total Revenue</h3>
          <p>₹{stats.totalRevenue}</p>
        </div>
        <div className="card">
          <h3>🍭 Total Sweets</h3>
          <p>{stats.totalSweets}</p>
        </div>
        <div className="card">
          <h3>⚠️ Low Stock Items</h3>
          <p>{stats.lowStock}</p>
        </div>
      </div>

      {/* --- Sweet List --- */}
      <div className="sweet-list">
        <h2>Available Sweets 🍬</h2>
        {sweets.length === 0 ? (
          <p>No sweets available.</p>
        ) : (
          <div className="sweet-grid">
            {sweets.map((sweet) => (
              <div className="sweet-card" key={sweet.id}>
                <h3>{sweet.name}</h3>
                <p>Category: {sweet.category}</p>
                <p>Price: ₹{sweet.price}</p>
                <p>Stock: {sweet.quantity}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
