import json
import os
from datetime import datetime
from typing import List, Dict, Any

class OddsAnalyzer:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self.data = self._load_data()

    def _load_data(self) -> Dict[str, Any]:
        with open(self.data_path, 'r') as f:
            return json.load(f)

    @staticmethod
    def american_to_implied_prob(odds: float) -> float:
        if odds < 0:
            return abs(odds) / (abs(odds) + 100)
        else:
            return 100 / (odds + 100)

    @staticmethod
    def calculate_vig(implied_probs: List[float]) -> float:
        return sum(implied_probs) - 1

    def analyze(self) -> str:
        odds_records = self.data.get('odds', [])
        games = {}
        for record in odds_records:
            game_id = record['game_id']
            if game_id not in games:
                games[game_id] = []
            games[game_id].append(record)

        briefing = f"# NBA Daily Market Briefing - {datetime.now().strftime('%Y-%m-%d')}\n\n"
        
        anomalies = []
        opportunities = []
        market_overview = []

        # 1. Market Overview & Best Odds
        briefing += "## 🏀 Market Overview & Best Odds\n"
        for game_id, records in games.items():
            home_team = records[0]['home_team']
            away_team = records[0]['away_team']
            briefing += f"### {away_team} @ {home_team}\n"
            
            # Best Moneyline
            best_home_ml = max(records, key=lambda x: x['markets']['moneyline']['home_odds'])
            best_away_ml = max(records, key=lambda x: x['markets']['moneyline']['away_odds'])
            
            briefing += f"- **Best Moneyline:** {home_team} {best_home_ml['markets']['moneyline']['home_odds']} ({best_home_ml['sportsbook']}) | {away_team} {best_away_ml['markets']['moneyline']['away_odds']} ({best_away_ml['sportsbook']})\n"
            
            # Check Arbitrage in Moneyline
            h_prob = self.american_to_implied_prob(best_home_ml['markets']['moneyline']['home_odds'])
            a_prob = self.american_to_implied_prob(best_away_ml['markets']['moneyline']['away_odds'])
            if h_prob + a_prob < 1:
                opportunities.append(f"💸 **Arbitrage Opportunity:** {away_team} @ {home_team} (ML) - Home: {best_home_ml['sportsbook']} ({best_home_ml['markets']['moneyline']['home_odds']}), Away: {best_away_ml['sportsbook']} ({best_away_ml['markets']['moneyline']['away_odds']})")

            # Check for stale lines (more than 12 hours old from the most recent update)
            latest_time = max(datetime.fromisoformat(r['last_updated'].replace('Z', '')) for r in records)
            for r in records:
                r_time = datetime.fromisoformat(r['last_updated'].replace('Z', ''))
                if (latest_time - r_time).total_seconds() > 3600 * 4: # 4 hours for sample data sensitivity
                    anomalies.append(f"⏳ **Stale Line:** {r['sportsbook']} for {away_team}@{home_team} (Updated: {r['last_updated']})")

            # Check for outlier prices (Moneyline)
            ml_home_odds = [r['markets']['moneyline']['home_odds'] for r in records]
            avg_ml_home = sum(ml_home_odds) / len(ml_home_odds)
            for r in records:
                if abs(r['markets']['moneyline']['home_odds'] - avg_ml_home) > 30: # 30 points deviation
                    anomalies.append(f"🚨 **Outlier Price:** {r['sportsbook']} has {home_team} ML at {r['markets']['moneyline']['home_odds']} (Consensus approx {int(avg_ml_home)})")

        # 2. Flagged Anomalies
        briefing += "\n## 🚨 Flagged Anomalies\n"
        if anomalies:
            for anomaly in list(set(anomalies)): # Deduplicate
                briefing += f"- {anomaly}\n"
        else:
            briefing += "- No significant anomalies detected.\n"

        # 3. Top Value Opportunities
        briefing += "\n## 💰 Top Value Opportunities\n"
        if opportunities:
            for opp in opportunities:
                briefing += f"- {opp}\n"
        else:
            briefing += "- No immediate arbitrage or high-value outliers found.\n"

        # 4. Sportsbook Quality Rankings (Vig Analysis)
        briefing += "\n## 📊 Sportsbook Quality (Avg Vig)\n"
        book_vigs = {}
        for record in odds_records:
            sb = record['sportsbook']
            ml = record['markets']['moneyline']
            vig = self.calculate_vig([
                self.american_to_implied_prob(ml['home_odds']),
                self.american_to_implied_prob(ml['away_odds'])
            ])
            if sb not in book_vigs:
                book_vigs[sb] = []
            book_vigs[sb].append(vig)
        
        sorted_vigs = sorted([(sb, sum(v)/len(v)) for sb, v in book_vigs.items()], key=lambda x: x[1])
        for sb, avg_vig in sorted_vigs:
            briefing += f"- **{sb}:** {avg_vig:.2%} average margin\n"

        # Save briefing
        briefing_dir = "briefing"
        os.makedirs(briefing_dir, exist_ok=True)
        filename = f"briefing_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        filepath = os.path.join(briefing_dir, filename)
        with open(filepath, 'w') as f:
            f.write(briefing)
        
        # Also symlink or save as latest.md for chat easy access
        latest_path = os.path.join(briefing_dir, "latest.md")
        with open(latest_path, 'w') as f:
            f.write(briefing)

        return briefing
