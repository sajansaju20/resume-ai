"use client";

import { motion } from "framer-motion";
import {
  ArrowRight,
  Brain,
  FileText,
  ShieldCheck,
  Sparkles,
} from "lucide-react";
import Link from "next/link";

export default function Home() {
  return (
    <main className="min-h-screen bg-[#050505] text-white">

      {/* Navbar */}

      <nav className="flex items-center justify-between px-8 py-6 max-w-7xl mx-auto">

        <div className="flex items-center gap-3">

          <div className="w-10 h-10 rounded-xl bg-cyan-400/10 border border-cyan-400/30 flex items-center justify-center">

            <Brain className="w-5 h-5 text-cyan-400" />

          </div>

          <span className="text-xl font-semibold">
            ResumeAI
          </span>

        </div>

        <Link
          href="/analyze"
          className="px-5 py-2.5 rounded-xl bg-white text-black font-medium hover:bg-cyan-300 transition"
        >
          Analyze Resume
        </Link>

      </nav>

      {/* Hero */}

      <section className="max-w-6xl mx-auto px-6 pt-24 pb-20 text-center">

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >

          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full border border-cyan-400/20 bg-cyan-400/5 text-cyan-300 text-sm mb-8">

            <Sparkles className="w-4 h-4" />

            Powered by Local LLM

          </div>

          <h1 className="text-5xl md:text-7xl font-bold tracking-tight">

            Your Resume.

            <br />

            <span className="text-cyan-400">
              Smarter.
            </span>

          </h1>

          <p className="mt-7 text-lg text-gray-400 max-w-2xl mx-auto">

            Analyze your resume with a privacy-first AI system.
            Get ATS insights, job matching, missing skills,
            and actionable recommendations — without API keys.

          </p>

          <div className="mt-10 flex justify-center">

            <Link
              href="/analyze"
              className="group flex items-center gap-3 px-7 py-4 rounded-2xl bg-cyan-400 text-black font-semibold hover:bg-cyan-300 transition"
            >

              Analyze My Resume

              <ArrowRight
                className="w-5 h-5 group-hover:translate-x-1 transition"
              />

            </Link>

          </div>

        </motion.div>

      </section>

      {/* Features */}

      <section className="max-w-6xl mx-auto px-6 pb-24">

        <div className="grid md:grid-cols-3 gap-5">

          <Feature
            icon={<FileText />}
            title="Resume Intelligence"
            description="Extract structured information from PDF and DOCX resumes using a local LLM."
          />

          <Feature
            icon={<Brain />}
            title="Job Matching"
            description="Compare your resume with job descriptions and identify important skill gaps."
          />

          <Feature
            icon={<ShieldCheck />}
            title="Privacy First"
            description="Your resume stays on your machine. No external LLM API keys required."
          />

        </div>

      </section>

    </main>
  );
}


function Feature({
  icon,
  title,
  description,
}: {
  icon: React.ReactNode;
  title: string;
  description: string;
}) {

  return (

    <motion.div
      whileHover={{ y: -5 }}
      className="p-7 rounded-2xl border border-white/10 bg-white/[0.03] hover:border-cyan-400/30 transition"
    >

      <div className="w-11 h-11 rounded-xl bg-cyan-400/10 text-cyan-400 flex items-center justify-center mb-5">

        {icon}

      </div>

      <h3 className="text-lg font-semibold mb-2">
        {title}
      </h3>

      <p className="text-gray-400 text-sm leading-6">
        {description}
      </p>

    </motion.div>

  );
}