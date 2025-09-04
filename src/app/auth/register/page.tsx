// src/app/auth/register/page.tsx
"use client";

import { useState } from "react";
import API from "../../../services/api";

export default function RegisterPage() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await API.post("/users/", { username, password });
      setMessage("Account created! Please login.");
    } catch {
      setMessage("Error creating account.");
    }
  };

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-900 text-white">
      <form
        onSubmit={handleRegister}
        className="p-6 bg-gray-800 rounded-xl shadow-lg w-80"
      >
        <h1 className="text-2xl font-bold mb-4">Register</h1>
        {message && <p className="mb-2">{message}</p>}

        <input
          type="text"
          placeholder="Username"
          className="w-full p-2 mb-3 rounded bg-gray-700"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />

        <input
          type="password"
          placeholder="Password"
          className="w-full p-2 mb-3 rounded bg-gray-700"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button
          type="submit"
          className="w-full bg-blue-600 hover:bg-blue-700 py-2 rounded"
        >
          Register
        </button>
      </form>
    </div>
  );
}
