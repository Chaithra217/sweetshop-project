import React, { useState } from "react";
import api from "../api/api";

export default function SweetForm() {
  const [sweet, setSweet] = useState({ name: "", category: "", price: "", quantity: "" });
  const [msg, setMsg] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;
    setSweet({ ...sweet, [name]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post("/sweets", sweet);
      setMsg("✅ Sweet added successfully!");
      setSweet({ name: "", category: "", price: "", quantity: "" });
    } catch (err) {
      setMsg("❌ Failed to add sweet (only admins allowed)");
    }
  };

  return (
    <div>
      <h2>Add Sweet (Admin)</h2>
      <form onSubmit={handleSubmit}>
        <input name="name" placeholder="Name" value={sweet.name} onChange={handleChange} required />
        <input name="category" placeholder="Category" value={sweet.category} onChange={handleChange} required />
        <input name="price" type="number" placeholder="Price" value={sweet.price} onChange={handleChange} required />
        <input name="quantity" type="number" placeholder="Quantity" value={sweet.quantity} onChange={handleChange} required />
        <button type="submit">Add Sweet</button>
      </form>
      <p>{msg}</p>
    </div>
  );
}
