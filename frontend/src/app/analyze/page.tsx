"use client";

import { useState } from "react";
import { Upload, FileText, Loader2 } from "lucide-react";
import { analyzeResume } from "@/lib/api";

export default function AnalyzePage() {

  const [file, setFile] = useState<File | null>(null);

  const [jobDescription, setJobDescription] =
    useState("");

  const [loading, setLoading] =
    useState(false);

  const [result, setResult] =
    useState<any>(null);

  const [error, setError] =
    useState("");

  async function handleAnalyze() {

    if (!file) {
      setError("Please upload your resume.");
      return;
    }

    try {

      setLoading(true);
      setError("");

      const data = await analyzeResume(
        file,
        jobDescription
      );

      setResult(data.analysis);

    } catch (err: any) {

      setError(
        err.message || "Something went wrong."
      );

    } finally {

      setLoading(false);

    }
  }

  return (

    <main className="min-h-screen bg-[#050505] text-white px-6 py-10">

      <div className="max-w-5xl mx-auto">

        <h1 className="text-4xl font-bold">
          Resume Analysis
        </h1>

        <p className="text-gray-400 mt-2">
          Upload your resume and let your local AI analyze it.
        </p>

        {/* Upload */}

        <div className="mt-10 border border-white/10 bg-white/[0.03] rounded-2xl p-8">

          <label className="block cursor-pointer">

            <div className="border-2 border-dashed border-white/10 rounded-xl p-12 text-center hover:border-cyan-400/40 transition">

              <Upload className="w-10 h-10 mx-auto text-cyan-400 mb-4" />

              <p className="font-medium">
                {file
                  ? file.name
                  : "Drop your resume here"}
              </p>

              <p className="text-sm text-gray-500 mt-2">
                PDF or DOCX
              </p>

            </div>

            <input
              type="file"
              accept=".pdf,.docx"
              className="hidden"
              onChange={(e) =>
                setFile(
                  e.target.files?.[0] || null
                )
              }
            />

          </label>

          {/* Job Description */}

          <div className="mt-8">

            <label className="text-sm text-gray-300">
              Job Description
              <span className="text-gray-600">
                {" "}optional
              </span>
            </label>

            <textarea
              value={jobDescription}
              onChange={(e) =>
                setJobDescription(e.target.value)
              }
              placeholder="Paste the job description here..."
              className="mt-3 w-full min-h-40 rounded-xl bg-black border border-white/10 p-4 outline-none focus:border-cyan-400/50 resize-none"
            />

          </div>

          {error && (

            <div className="mt-5 text-red-400 text-sm">
              {error}
            </div>

          )}

          <button
            onClick={handleAnalyze}
            disabled={loading}
            className="mt-6 w-full py-4 rounded-xl bg-cyan-400 text-black font-semibold hover:bg-cyan-300 disabled:opacity-50 transition flex items-center justify-center gap-2"
          >

            {loading ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                Analyzing...
              </>
            ) : (
              <>
                <FileText className="w-5 h-5" />
                Analyze Resume
              </>
            )}

          </button>

        </div>

        {/* Results */}

        {result && (

          <div className="mt-10 space-y-5">

            <div className="grid md:grid-cols-3 gap-5">

              <ScoreCard
                title="Resume Score"
                value={result.resume_score.score}
              />

              <ScoreCard
                title="ATS Score"
                value={result.ats_analysis.ats_score}
              />

              <ScoreCard
                title="Job Match"
                value={
                  result.job_match
                    ? result.job_match.match_score
                    : null
                }
              />

            </div>

          </div>

        )}

      </div>

    </main>
  );
}


function ScoreCard({
  title,
  value,
}: {
  title: string;
  value: number | null;
}) {

  return (

    <div className="rounded-2xl border border-white/10 bg-white/[0.03] p-7">

      <p className="text-gray-400 text-sm">
        {title}
      </p>

      <div className="mt-3 text-4xl font-bold">

        {value !== null
          ? `${value}/100`
          : "—"}

      </div>

    </div>

  );
}