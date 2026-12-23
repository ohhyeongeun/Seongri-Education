"""Local JSON persistence layer for Seongri-Education CLI."""

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Dict, List

STAGE_KEYS = ("ipji", "geogyeong", "gungri", "yeokhaeng", "seongchal", "susin")


def default_journal() -> Dict[str, Any]:
    return {
        "completed_stages": [],
        "meditations": [],
        "inquiries": [],
        "reflections": [],
    }


class CultivationStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> Dict[str, Any]:
        if not self.path.exists():
            return default_journal()
        data = json.loads(self.path.read_text(encoding="utf-8"))
        base = default_journal()
        base.update(data)
        return base

    def save(self, data: Dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def mark_stage_complete(self, stage_id: str) -> Dict[str, Any]:
        if stage_id not in STAGE_KEYS:
            raise ValueError(f"Unknown stage '{stage_id}'. Valid stages: {', '.join(STAGE_KEYS)}")
        data = self.load()
        if stage_id not in data["completed_stages"]:
            data["completed_stages"].append(stage_id)
            self.save(data)
        return data

    def add_meditation(self, minutes: int, mood: str, note: str = "") -> Dict[str, Any]:
        if minutes <= 0:
            raise ValueError("Meditation minutes must be a positive integer.")
        data = self.load()
        entry = {
            "timestamp": datetime.now().isoformat(timespec="minutes"),
            "minutes": int(minutes),
            "mood": mood.strip() or "평온함",
            "note": note.strip(),
        }
        data["meditations"].insert(0, entry)
        self.save(data)
        return entry

    def add_inquiry(
        self,
        title: str,
        bakhak: str,
        simmun: str,
        sinsa: str,
        myeongbyeon: str,
        dokhaeng: str,
    ) -> Dict[str, Any]:
        data = self.load()
        entry = {
            "timestamp": datetime.now().isoformat(timespec="minutes"),
            "title": title.strip(),
            "bakhak": bakhak.strip(),
            "simmun": simmun.strip(),
            "sinsa": sinsa.strip(),
            "myeongbyeon": myeongbyeon.strip(),
            "dokhaeng": dokhaeng.strip(),
        }
        data["inquiries"].insert(0, entry)
        self.save(data)
        return entry

    def add_reflection(
        self,
        scores: Dict[str, int],
        jagyeom: str,
        ilsin: str,
    ) -> Dict[str, Any]:
        validated: Dict[str, int] = {}
        for key in STAGE_KEYS:
            val = int(scores.get(key, 3))
            if not 1 <= val <= 5:
                raise ValueError(f"Score for '{key}' must be between 1 and 5, got {val}.")
            validated[key] = val
        avg = round(sum(validated.values()) / len(STAGE_KEYS), 2)
        data = self.load()
        entry = {
            "timestamp": datetime.now().isoformat(timespec="minutes"),
            "scores": validated,
            "average": avg,
            "jagyeom": jagyeom.strip(),
            "ilsin": ilsin.strip(),
        }
        data["reflections"].insert(0, entry)
        self.save(data)
        return entry

    def summary_report(self) -> Dict[str, Any]:
        data = self.load()
        reflections: List[Dict[str, Any]] = data["reflections"]
        meditations: List[Dict[str, Any]] = data["meditations"]
        averages: Dict[str, float] = {}
        if reflections:
            for key in STAGE_KEYS:
                averages[key] = round(
                    sum(r["scores"][key] for r in reflections) / len(reflections),
                    2,
                )
            overall = round(sum(averages.values()) / len(STAGE_KEYS), 2)
            weakest = min(STAGE_KEYS, key=lambda k: averages[k])
        else:
            for key in STAGE_KEYS:
                averages[key] = 0.0
            overall = 0.0
            weakest = "ipji"

        return {
            "completed_stages_count": len(data["completed_stages"]),
            "completed_stages": list(data["completed_stages"]),
            "meditation_sessions": len(meditations),
            "meditation_total_minutes": sum(int(m["minutes"]) for m in meditations),
            "inquiry_count": len(data["inquiries"]),
            "reflection_count": len(reflections),
            "stage_averages": averages,
            "overall_average": overall,
            "recommended_focus": weakest,
        }
