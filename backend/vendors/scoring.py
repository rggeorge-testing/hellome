# TODO: This scoring stub returns vendors unranked with a placeholder score of 0.
# Your job is to replace this with a real scoring algorithm.
#
# Fields available on each vendor:
#   - unit_cost (int, USD): lower = better value
#   - delivery_weeks (int): lower = faster delivery
#   - form_factor (str, ordered): "fixed" → "vehicle_mounted" → "semi_portable" → "man_portable" → "sidearm"
#   - range_km (float): detection/defeat range in km
#   - system_weight_kg (float): total system weight in kg
#
# The weights dict has keys: "cost", "speed", "technical"
# You'll need to decide how to map these 5 vendor fields onto the 3 weight dimensions,
# how to normalize across different units, and how to handle null values.


def rank_vendors(vendors, weights):
    results = []
    for vendor in vendors:
        results.append({
            "vendor": vendor,
            "total_score": 0.0,
            "score_breakdown": {
                "cost": 0.0,
                "speed": 0.0,
                "technical": 0.0,
            },
        })
    return results
