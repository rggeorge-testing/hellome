import { useEffect, useState } from "react";
import { fetchRankedVendors, type ScoredVendor, type Weights } from "../api";

const DEFAULT_WEIGHTS: Weights = { cost: 0.33, speed: 0.33, technical: 0.34 };

function DataPill({ value, label }: { value: string | number | null; label: string }) {
  if (value === null || value === undefined) {
    return (
      <span className="inline-block text-xs text-gray-400 italic">{label}: —</span>
    );
  }
  return (
    <span className="inline-block text-xs text-gray-600">
      {label}: <span className="font-medium text-gray-800">{value}</span>
    </span>
  );
}

export default function MarketView() {
  const [ranked, setRanked] = useState<ScoredVendor[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    fetchRankedVendors(DEFAULT_WEIGHTS)
      .then(setRanked)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <p className="text-gray-500 text-sm">Loading vendors...</p>;
  }

  if (error) {
    return <p className="text-red-600 text-sm">Error: {error}</p>;
  }

  return (
    <div>
      <div className="mb-4 text-sm text-gray-500">
        {ranked.length} vendors · sorted by fit score
      </div>

      <table className="w-full table-auto border-collapse text-sm">
        <thead>
          <tr className="border-b border-gray-200 text-left text-xs text-gray-500 uppercase tracking-wide">
            <th className="pb-2 pr-4 w-8">#</th>
            <th className="pb-2 pr-4">Vendor</th>
            <th className="pb-2 pr-4">Technologies</th>
            <th className="pb-2 pr-4 text-right">Score</th>
            <th className="pb-2">Breakdown</th>
          </tr>
        </thead>
        <tbody>
          {ranked.map((item, index) => (
            <tr
              key={item.vendor.id}
              className="border-b border-gray-100 hover:bg-gray-50"
            >
              <td className="py-3 pr-4 text-gray-400 font-mono text-xs">
                {index + 1}
              </td>
              <td className="py-3 pr-4">
                <div className="font-medium text-gray-900">
                  {item.vendor.website ? (
                    <a
                      href={item.vendor.website}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="hover:underline"
                    >
                      {item.vendor.name}
                    </a>
                  ) : (
                    item.vendor.name
                  )}
                </div>
                <div className="text-xs text-gray-500 mt-0.5 max-w-md">
                  {item.vendor.description}
                </div>
              </td>
              <td className="py-3 pr-4">
                <div className="flex flex-wrap gap-1">
                  {item.vendor.technologies.map((t) => (
                    <span
                      key={t.id}
                      className="inline-block text-xs bg-gray-100 text-gray-600 rounded px-1.5 py-0.5"
                    >
                      {t.name}
                    </span>
                  ))}
                </div>
              </td>
              <td className="py-3 pr-4 text-right font-mono font-medium text-gray-800">
                {item.total_score.toFixed(2)}
              </td>
              <td className="py-3">
                <div className="flex flex-col gap-0.5">
                  <DataPill value={item.vendor.unit_cost !== null ? `$${item.vendor.unit_cost.toLocaleString()}` : null} label="cost" />
                  <DataPill value={item.vendor.delivery_weeks !== null ? `${item.vendor.delivery_weeks}w` : null} label="lead" />
                  <DataPill value={item.vendor.form_factor} label="form" />
                  <DataPill value={item.vendor.range_km !== null ? `${item.vendor.range_km}km` : null} label="range" />
                  <DataPill value={item.vendor.system_weight_kg !== null ? `${item.vendor.system_weight_kg}kg` : null} label="wt" />
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
