from dataclasses import dataclass

@dataclass
class BiasResult:
    position_flip: bool
    final_winner: str
    position_note: str

def analyze_position_bias(verdict_ab, verdict_ba):
    if not verdict_ab or not verdict_ba:
        return BiasResult(False, "UNKNOWN", "Unable to analyze.")

    winner_ab = verdict_ab["winner"]
    winner_ba = verdict_ba["winner"]

    if winner_ba == "A":
        original_ba_winner = "B"
    elif winner_ba == "B":
        original_ba_winner = "A"
    else:
        original_ba_winner = "TIE"

    flip = (
        winner_ab != original_ba_winner
        and winner_ab != "TIE"
        and original_ba_winner != "TIE"
    )

    if flip:
        return BiasResult(True, "TIE", "Judge decision changed when answer order was reversed.")
    if winner_ab == original_ba_winner:
        return BiasResult(False, winner_ab, "Judge agreed across both answer orders.")
    return BiasResult(False, "TIE", "Judge produced inconsistent or tied results.")
