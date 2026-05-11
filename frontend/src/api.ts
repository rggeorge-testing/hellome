const API_BASE = "http://localhost:8000";

export interface Technology {
  id: string;
  name: string;
  category: string;
}

export interface Vendor {
  id: string;
  name: string;
  description: string;
  website: string | null;
  unit_cost: number | null;
  delivery_weeks: number | null;
  form_factor: string | null;
  range_km: number | null;
  system_weight_kg: number | null;
  technologies: Technology[];
  created_at: string;
}

export interface ScoreBreakdown {
  cost: number;
  speed: number;
  technical: number;
}

export interface ScoredVendor {
  vendor: Vendor;
  total_score: number;
  score_breakdown: ScoreBreakdown;
}

export interface Weights {
  cost: number;
  speed: number;
  technical: number;
}

export async function fetchRankedVendors(weights: Weights): Promise<ScoredVendor[]> {
  const response = await fetch(`${API_BASE}/api/score/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ weights }),
  });

  if (!response.ok) {
    throw new Error(`Score API returned ${response.status}`);
  }

  return response.json();
}

export async function fetchRequirements() {
  const response = await fetch(`${API_BASE}/api/requirements/`);
  if (!response.ok) {
    throw new Error(`Requirements API returned ${response.status}`);
  }
  return response.json();
}
