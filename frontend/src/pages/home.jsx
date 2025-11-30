import React from "react";
import { motion } from "framer-motion";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-blue-50 overflow-hidden">

      {/* === FLOATING BACKGROUND ICONS === */}
      <motion.img
        src="https://cdn-icons-png.flaticon.com/512/684/684908.png"
        className="w-24 absolute top-20 left-20 opacity-10"
        animate={{ y: [0, 20, 0] }}
        transition={{ repeat: Infinity, duration: 6 }}
      />
      <motion.img
        src="https://cdn-icons-png.flaticon.com/512/854/854866.png"
        className="w-20 absolute top-40 right-32 opacity-10"
        animate={{ y: [0, -20, 0] }}
        transition={{ repeat: Infinity, duration: 7 }}
      />

      {/* === HERO SECTION === */}
      <div className="max-w-6xl mx-auto text-center pt-32 px-6">
        
        {/* Animated Title */}
        <motion.h1
          initial={{ opacity: 0, y: -30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
          className="text-6xl md:text-7xl font-extrabold text-gray-900 tracking-tight"
        >
          Explore Smarter with  
          <span className="text-indigo-600"> TripVerse AI</span>
        </motion.h1>

        {/* Subtext */}
        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4, duration: 1 }}
          className="mt-6 text-xl text-gray-600"
        >
          Your AI-powered travel companion — itineraries, planning, destinations, hotels & instant help.
        </motion.p>

        {/* Buttons */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.8 }}
          className="mt-10 flex justify-center gap-5"
        >
          <a
            href="/chat"
            className="px-10 py-4 text-lg text-white bg-indigo-600 rounded-full shadow-xl hover:bg-indigo-700 hover:scale-105 transition-all"
          >
            🚀 Start Chat
          </a>
          <a
            href="/destinations"
            className="px-10 py-4 text-lg bg-white border border-gray-300 rounded-full shadow hover:shadow-lg hover:scale-105 transition-all"
          >
            🌍 Explore Destinations
          </a>
        </motion.div>
      </div>

      {/* === FEATURE CARDS === */}
      <motion.div
        initial={{ opacity: 0, y: 40 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 1, duration: 1 }}
        className="max-w-6xl mx-auto mt-28 grid md:grid-cols-3 gap-10 px-6 pb-28"
      >

        {/* Card 1 */}
        <div className="p-8 bg-white/60 backdrop-blur-xl rounded-3xl shadow-xl hover:shadow-2xl border border-white/40 transition-all">
          <h3 className="text-2xl font-semibold text-indigo-600">AI Travel Chat</h3>
          <p className="mt-2 text-gray-700">
            Ask anything — destinations, budgets, itineraries, food, safety & more.
          </p>
        </div>

        {/* Card 2 */}
        <div className="p-8 bg-white/60 backdrop-blur-xl rounded-3xl shadow-xl hover:shadow-2xl border border-white/40 transition-all">
          <h3 className="text-2xl font-semibold text-indigo-600">Smart Itineraries</h3>
          <p className="mt-2 text-gray-700">
            Get personalized 1–7 day plans for any city or country with AI.
          </p>
        </div>

        {/* Card 3 */}
        <div className="p-8 bg-white/60 backdrop-blur-xl rounded-3xl shadow-xl hover:shadow-2xl border border-white/40 transition-all">
          <h3 className="text-2xl font-semibold text-indigo-600">Explore Destinations</h3>
          <p className="mt-2 text-gray-700">
            View curated travel spots, stays, prices, attractions & hidden gems.
          </p>
        </div>

      </motion.div>
    </div>
  );
}
