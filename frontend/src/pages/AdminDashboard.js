// src/pages/AdminDashboard.js
import React, { useEffect, useState } from "react";
import api from "../api/api";

const AdminDashboard = () => {
  const [sweets, setSweets] = useState([]);
  const [form, setForm] = useState({
    name: "",
    category: "",
    price: "",
    quantity: "",
  });
  const [editId, setEditId] = useState(null);

  // Fetch sweets list
  const loadSweets = async () => {
    try {
      const res = await api.get("/sweets");
      setSweets(res.data);
    } catch (err) {
      console.error("Error loading sweets:", err);
    }
  };

  // Add or update a sweet
  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editId) {
        await api.put(`/sweets/${editId}`, form);
        alert("Sweet updated!");
      } else {
        await api.post("/sweets", form);
        alert("Sweet added!");
      }
      setForm({ name: "", category: "", price: "", quantity: "" });
      setEditId(null);
      loadSweets();
    } catch (err) {
      alert("Error: only admin can perform this action.");
    }
  };

  // Delete sweet
  const handleDelete = async (id) => {
    if (!window.confirm("Delete this sweet?")) return;
    try {
      await api.delete(`/sweets/${id}`);
      alert("Sweet deleted!");
      loadSweets();
    } catch (err) {
      alert("Delete failed. Only admin can delete sweets.");
    }
  };

  // Restock sweet
  const handleRestock = async (id) => {
    const qty = prompt("Enter quantity to restock:");
    if (!qty) return;
    try {
      await api.post(`/sweets/${id}/restock?quantity=${qty}`);
      alert("Sweet restocked!");
      loadSweets();
    } catch (err) {
      alert("Restock failed. Only admin can restock.");
    }
  };

  // Edit sweet (load data into form)
  const handleEdit = (sweet) => {
    setForm({
      name: sweet.name,
      category: sweet.category,
      price: sweet.price,
      quantity: sweet.quantity,
    });
    setEditId(sweet.id);
  };

  useEffect(() => {
    loadSweets();
  }, []);

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>⚙️ Admin Dashboard</h1>

      <form onSubmit={handleSubmit} style={{ marginBottom: "20px" }}>
        <h3>{editId ? "Edit Sweet" : "Add New Sweet"}</h3>
        <input
          placeholder="Name"
          value={form.name}
          onChange={(e) => setForm({ ...form, name: e.target.value })}
          required
        />
        <input
          placeholder="Category"
          value={form.category}
          onChange={(e) => setForm({ ...form, category: e.target.value })}
          required
        />
        <input
          type="number"
          placeholder="Price"
          value={form.price}
          onChange={(e) => setForm({ ...form, price: e.target.value })}
          required
        />
        <input
          type="number"
          placeholder="Quantity"
          value={form.quantity}
          onChange={(e) => setForm({ ...form, quantity: e.target.value })}
          required
        />
        <button type="submit">{editId ? "Update" : "Add"}</button>
        {editId && (
          <button
            type="button"
            onClick={() => {
              setEditId(null);
              setForm({ name: "", category: "", price: "", quantity: "" });
            }}
          >
            Cancel
          </button>
        )}
      </form>

      <h2>🍬 All Sweets</h2>
      <ul>
        {sweets.map((sweet) => (
          <li key={sweet.id}>
            <b>{sweet.name}</b> — ₹{sweet.price} ({sweet.quantity} pcs)
            <button onClick={() => handleEdit(sweet)}>Edit</button>
            <button onClick={() => handleRestock(sweet.id)}>Restock</button>
            <button onClick={() => handleDelete(sweet.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default AdminDashboard;
