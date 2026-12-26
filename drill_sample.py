"""Minimal sample drill for capital markets interview preparation."""

DRILLS = [
    {
        "id": "fx-rates-01",
        "topic": "FX Forwards & Interest Rate Parity",
        "prompt": "Spot EUR/USD is 1.0850. If USD 3M rate is 4.50% and EUR 3M rate is 2.75% (ACT/360), is the 3M forward at a premium or discount?",
        "key_points": [
            "Higher yield currency trades at a forward discount",
            "Approx. points = Spot * (r_usd - r_eur) * (days / 360)",
            "Mention bid/ask funding and cross-currency basis in desk interviews",
        ],
    }
]


def list_topics() -> list[str]:
    return [d["topic"] for d in DRILLS]


if __name__ == "__main__":
    for drill in DRILLS:
        print(f"[{drill['id']}] {drill['topic']}: {drill['prompt']}")
