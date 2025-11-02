import React, { useEffect, useState } from "react";
import api from "../api/api";

export default function SweetList() {
  const [sweets, setSweets] = useState([]);

  useEffect(() => {
    fetchSweets();
  }, []);

  const fetchSweets = async () => {
    const res = await api.get("/sweets");
    setSweets(res.data);
  };

  const purchaseSweet = async (id) => {
    try {
      await api.post(`/sweets/${id}/purchase?quantity=1`);
      fetchSweets();
    } catch (err) {
      alert("Not enough stock or unauthorized!");
    }
  };

  return (
    <div>
      <h2>Available Sweets 🍬</h2>
      <ul>
        {sweets.map((sweet) => (
          <li key={sweet.id}>
            <b>{sweet.name}</b> — ₹{sweet.price} — Qty: {sweet.quantity}
            <button onClick={() => purchaseSweet(sweet.id)} disabled={sweet.quantity === 0}>
              Purchase
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
