import MarketView from "./components/MarketView";

export default function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b border-gray-200 px-6 py-4">
        <h1 className="text-xl font-semibold text-gray-900">Vendor Scoring — Market View</h1>
        <p className="text-sm text-gray-500 mt-0.5">Counter-UAS RFP · Ranked by fit score</p>
      </header>
      <main className="px-6 py-6">
        <MarketView />
      </main>
    </div>
  );
}
