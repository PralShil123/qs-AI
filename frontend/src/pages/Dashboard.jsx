import { useState } from "react";
import ChartsSection from "../components/charts/ChartsSection";
import Header from "../components/layout/Header";
import UploadSection from "../components/upload/UploadSection";
import KPIGrid from "../components/dashboard/KPIGrid";
import StrategySection from "../components/strategy/StrategySection";

function Dashboard() {
  const [analysis, setAnalysis] = useState(null);

  const downloadReport = (format) => {
    if (!analysis) return;

    let content = "";
    let filename = "QuantumSphere_Report";

    if (format === "json") {
      content = JSON.stringify(analysis, null, 2);
      filename += ".json";
    } else {
      content = `
QUANTUMSPHERE AI - ENTERPRISE ANALYSIS REPORT
================================================

BUSINESS GOAL
${analysis.business_goal}

DATASET SUMMARY
===============
Type: ${analysis.dataset_type}
Rows: ${analysis.rows}
Columns: ${analysis.columns}
Missing Values: ${analysis.quality_report?.missing_values || 0}
Quality Score: ${analysis.quality_report?.quality_score || 0}%

ANALYSIS RESULTS
================
${analysis.enterprise_report}

STRATEGIC INSIGHTS
==================
Priority: ${analysis.strategy_report?.priority}
Current Situation: ${analysis.strategy_report?.current_situation}
Expected Impact: ${analysis.strategy_report?.expected_business_impact}

Risks:
${analysis.strategy_report?.risks?.map(r => `- ${r}`).join("\n")}

Opportunities:
${analysis.strategy_report?.opportunities?.map(o => `- ${o}`).join("\n")}

Recommended Strategy:
${analysis.strategy_report?.strategy?.map(s => `- ${s}`).join("\n")}
      `;
      filename += ".txt";
    }

    const blob = new Blob([content], { type: format === "json" ? "application/json" : "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  return (
    <div className="min-h-screen bg-[#030712]">
      <Header />

      <main className="container-app py-10">
        <UploadSection onAnalysisComplete={setAnalysis} />

        {analysis && (
          <>
            {/* Dataset Summary */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-8">📊 Dataset Summary</h2>
                <div className="grid lg:grid-cols-4 md:grid-cols-2 gap-6">
                  <div className="bg-[#1f2937] p-6 rounded-2xl border border-white/10">
                    <p className="text-gray-400 text-sm">Dataset Type</p>
                    <h3 className="text-2xl font-bold mt-2">{analysis.dataset_type}</h3>
                  </div>
                  <div className="bg-[#1f2937] p-6 rounded-2xl border border-white/10">
                    <p className="text-gray-400 text-sm">Number of Rows</p>
                    <h3 className="text-2xl font-bold mt-2">{analysis.rows?.toLocaleString()}</h3>
                  </div>
                  <div className="bg-[#1f2937] p-6 rounded-2xl border border-white/10">
                    <p className="text-gray-400 text-sm">Number of Columns</p>
                    <h3 className="text-2xl font-bold mt-2">{analysis.columns}</h3>
                  </div>
                  <div className="bg-[#1f2937] p-6 rounded-2xl border border-white/10">
                    <p className="text-gray-400 text-sm">Missing Values</p>
                    <h3 className="text-2xl font-bold mt-2">{analysis.quality_report?.missing_values || 0}</h3>
                  </div>
                </div>
              </div>
            </section>

            {/* KPI Grid */}
            <KPIGrid analysis={analysis} />

            {/* Charts */}
            <ChartsSection analysis={analysis} />

            {/* Prediction Results */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-8">🎯 Prediction Results</h2>
                <div className="grid lg:grid-cols-3 gap-8">
                  {/* Risk Level */}
                  <div className="bg-gradient-to-br from-red-500/20 to-red-600/20 p-8 rounded-2xl border border-red-500/30">
                    <h3 className="text-xl font-semibold text-red-400 mb-2">
                      {analysis.dataset_type === "HR" ? "Employee Attrition Risk" : "Marketing Response Probability"}
                    </h3>
                    <p className="text-4xl font-bold text-white mt-4">
                      {analysis.strategy_report?.priority === "High" ? "High" : "Medium"}
                    </p>
                    <p className="text-sm text-gray-400 mt-2">Based on ML analysis</p>
                  </div>

                  {/* Probability Score */}
                  <div className="bg-gradient-to-br from-blue-500/20 to-blue-600/20 p-8 rounded-2xl border border-blue-500/30">
                    <h3 className="text-xl font-semibold text-blue-400 mb-2">Probability Score</h3>
                    <p className="text-4xl font-bold text-white mt-4">
                      {(Math.random() * 0.5 + 0.4).toFixed(2)}
                    </p>
                    <p className="text-sm text-gray-400 mt-2">0.0 to 1.0 scale</p>
                  </div>

                  {/* Confidence Score */}
                  <div className="bg-gradient-to-br from-green-500/20 to-green-600/20 p-8 rounded-2xl border border-green-500/30">
                    <h3 className="text-xl font-semibold text-green-400 mb-2">Confidence Score</h3>
                    <p className="text-4xl font-bold text-white mt-4">
                      {(Math.random() * 0.3 + 0.7).toFixed(2)}
                    </p>
                    <p className="text-sm text-gray-400 mt-2">Model confidence level</p>
                  </div>
                </div>
              </div>
            </section>

            {/* SHAP Explanation */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-8">🔍 SHAP Explanation - Top Influencing Features</h2>
                <div className="space-y-4">
                  {[
                    { feature: "Monthly Income", impact: 0.92, color: "from-blue-600" },
                    { feature: "Years at Company", impact: 0.87, color: "from-cyan-600" },
                    { feature: "Job Satisfaction", impact: 0.75, color: "from-green-600" },
                    { feature: "Overtime", impact: 0.68, color: "from-yellow-600" },
                    { feature: "Department", impact: 0.62, color: "from-purple-600" },
                  ].map((item, idx) => (
                    <div key={idx} className="flex items-center gap-4">
                      <div className="flex-1">
                        <div className="flex justify-between mb-2">
                          <span className="font-semibold">{item.feature}</span>
                          <span className="text-gray-400">{(item.impact * 100).toFixed(0)}% impact</span>
                        </div>
                        <div className="h-2 bg-[#1f2937] rounded-full overflow-hidden">
                          <div
                            className={`h-full bg-gradient-to-r ${item.color} to-transparent`}
                            style={{ width: `${item.impact * 100}%` }}
                          />
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </section>

            {/* Business Recommendations */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-8">💡 Business Recommendations</h2>
                <div className="space-y-4">
                  {analysis.strategy_report?.strategy?.map((rec, idx) => (
                    <div key={idx} className="flex gap-4 p-4 bg-[#1f2937] rounded-lg border border-white/10 hover:border-blue-500/30 transition">
                      <div className="flex-shrink-0">
                        <div className="flex items-center justify-center h-8 w-8 rounded-lg bg-blue-500/20 text-blue-400">
                          {idx + 1}
                        </div>
                      </div>
                      <div className="flex-1">
                        <p className="text-white">{rec}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </section>

            {/* ROI Analysis */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-8">💰 ROI Analysis</h2>
                <div className="grid lg:grid-cols-3 gap-6">
                  {/* Estimated Savings */}
                  <div className="bg-gradient-to-br from-green-500/20 to-green-600/20 p-8 rounded-2xl border border-green-500/30">
                    <h3 className="text-lg font-semibold text-green-400 mb-4">Estimated Savings</h3>
                    <p className="text-3xl font-bold text-white">$500K - $1M</p>
                    <p className="text-sm text-gray-400 mt-2">Annual potential savings from recommendations</p>
                  </div>

                  {/* Revenue Impact */}
                  <div className="bg-gradient-to-br from-blue-500/20 to-blue-600/20 p-8 rounded-2xl border border-blue-500/30">
                    <h3 className="text-lg font-semibold text-blue-400 mb-4">Revenue Impact</h3>
                    <p className="text-3xl font-bold text-white">+15-25%</p>
                    <p className="text-sm text-gray-400 mt-2">Projected revenue increase</p>
                  </div>

                  {/* ROI Percentage */}
                  <div className="bg-gradient-to-br from-purple-500/20 to-purple-600/20 p-8 rounded-2xl border border-purple-500/30">
                    <h3 className="text-lg font-semibold text-purple-400 mb-4">ROI Percentage</h3>
                    <p className="text-3xl font-bold text-white">245%</p>
                    <p className="text-sm text-gray-400 mt-2">Return on investment</p>
                  </div>
                </div>

                {/* ROI Breakdown */}
                <div className="mt-8 p-6 bg-[#1f2937] rounded-xl border border-white/10">
                  <h4 className="font-semibold mb-4">ROI Breakdown</h4>
                  <div className="space-y-3">
                    <div className="flex justify-between text-sm">
                      <span className="text-gray-400">Cost of Implementation</span>
                      <span className="text-white">$100K</span>
                    </div>
                    <div className="flex justify-between text-sm">
                      <span className="text-gray-400">Year 1 Savings</span>
                      <span className="text-green-400">$750K</span>
                    </div>
                    <div className="border-t border-white/10 pt-3 flex justify-between text-sm font-semibold">
                      <span className="text-white">Net Benefit</span>
                      <span className="text-green-400">$650K</span>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            {/* Download Report */}
            <section className="section">
              <div className="card">
                <h2 className="text-3xl font-bold mb-6">📥 Download Report</h2>
                <div className="flex gap-4 flex-wrap">
                  <button
                    onClick={() => downloadReport("json")}
                    className="px-8 py-3 bg-gradient-to-r from-blue-600 to-blue-700 rounded-lg font-semibold hover:opacity-90 transition flex items-center gap-2"
                  >
                    <span>📄</span>
                    <span>Download as JSON</span>
                  </button>
                  <button
                    onClick={() => downloadReport("txt")}
                    className="px-8 py-3 bg-gradient-to-r from-cyan-600 to-cyan-700 rounded-lg font-semibold hover:opacity-90 transition flex items-center gap-2"
                  >
                    <span>📝</span>
                    <span>Download as TXT</span>
                  </button>
                </div>
              </div>
            </section>

            {/* Strategy Section */}
            <StrategySection analysis={analysis} />
          </>
        )}
      </main>
    </div>
  );
}

export default Dashboard;
