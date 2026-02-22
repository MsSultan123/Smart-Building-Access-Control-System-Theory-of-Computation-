
ALPHABET = {"C", "P", "A", "B", "F", "V", "R"}

# DFA Transition Table
T = {
    "S0":  {"C": "S1",  "P": "S2",  "A": "S3",  "B": "S4",  "F": "S29", "V": "S29", "R": "S29"},
    "S1":  {"C": "S29", "P": "S5",  "A": "S29", "B": "S29", "F": "S6",  "V": "S29", "R": "S29"},
    "S2":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S7",  "V": "S29", "R": "S8"},
    "S3":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S9",  "V": "S29", "R": "S29"},
    "S4":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S10", "V": "S29", "R": "S29"},
    "S5":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S11", "V": "S29", "R": "S12"},
    "S6":  {"C": "S29", "P": "S29", "A": "S29", "B": "S14", "F": "S29", "V": "S29", "R": "S29"},
    "S7":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S17", "R": "S29"},
    "S8":  {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S20", "V": "S29", "R": "S29"},
    "S9":  {"C": "S29", "P": "S29", "A": "S29", "B": "S24", "F": "S29", "V": "S22", "R": "S29"},
    "S10": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S26", "R": "S29"},
    "S11": {"C": "S29", "P": "S29", "A": "S13", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S12": {"C": "S29", "P": "S29", "A": "S13", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S13": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S14": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S15"},
    "S15": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S16", "R": "S29"},
    "S16": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S17": {"C": "S29", "P": "S29", "A": "S29", "B": "S18", "F": "S29", "V": "S29", "R": "S29"},
    "S18": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S19"},
    "S19": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S20": {"C": "S29", "P": "S29", "A": "S21", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S21": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S22": {"C": "S29", "P": "S29", "A": "S29", "B": "S23", "F": "S29", "V": "S29", "R": "S29"},
    "S23": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S24": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S25"},
    "S25": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S26": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S27"},
    "S27": {"C": "S29", "P": "S29", "A": "S28", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S28": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
    "S29": {"C": "S29", "P": "S29", "A": "S29", "B": "S29", "F": "S29", "V": "S29", "R": "S29"},
}

# Zone definitions
ZONES = {
    "Lobby":        ["C", "P", "F", "A"],
    "Lounge":       ["C", "P", "R", "A"],
    "Research Wing":["P", "F", "V", "B", "R"],
    "Server Room":  ["P", "R", "F", "A"],
    "Storage Room": ["A", "F", "V", "B"],
    "Laboratories": ["A", "F", "B", "R"],
    "Officers":     ["C", "F", "B", "R", "V"],
    "Security Room":["B", "F", "V", "R", "A"],
}

# Precompute expected final states for each zone
def final_state_no_print(seq):
    st = "S0"
    for s in seq:
        if s not in ALPHABET:
            return "S29"
        st = T[st][s]
        if st == "S29":
            break
    return st

ZONE_FINALS = {z: final_state_no_print(p) for z, p in ZONES.items()}

def simulate(sequence, verbose=True):
    state = "S0"
    if verbose:
        print(f"Start at {state}")
    for sym in sequence:
        if sym not in ALPHABET:
            if verbose:
                print(f"⚠️ Invalid symbol '{sym}' (allowed: {sorted(ALPHABET)})")
            return "S29", "invalid_symbol"
        nxt = T[state][sym]
        if verbose:
            print(f"On input '{sym}' → {state} → {nxt}")
        state = nxt
        if state == "S29":
            if verbose:
                print("Reached trap state ❌")
            return state, "trap"
    if verbose:
        print(f"Final state: {state}")
    return state, "ok"

def classify_denial(sequence, final_state, reason_flag):
    # reason_flag: "invalid_symbol", "trap", or "ok"
    if reason_flag == "invalid_symbol":
        return "Access Denied (invalid)"
    # exact match?
    for zone, pattern in ZONES.items():
        if sequence == pattern:
            expected = ZONE_FINALS[zone]
            if final_state == expected and final_state != "S29":
                return "Access Granted"
            # same length but wrong final state => order error
            return "Access Denied (order)"
    # sequence longer than some zone where prefix equals full zone => extra input
    for zone, pattern in ZONES.items():
        if len(sequence) > len(pattern) and sequence[:len(pattern)] == pattern:
            return "Access Denied (extra input)"
    # partial match (prefix of a zone)
    partial_matches = [z for z, p in ZONES.items() if sequence == p[:len(sequence)]]
    if partial_matches:
        return "Access Denied (incomplete)"
    # reached trap during processing => invalid order/invalid transition
    if reason_flag == "trap":
        return "Access Denied (order)"
    # otherwise not matching any zone and not trap => invalid sequence
    return "Access Denied (invalid)"

def main():
    print("Precomputed final states per zone:")
    for z, s in ZONE_FINALS.items():
        print(f" - {z}: {s}")
    raw = input("\nEnter authentication events separated by spaces (e.g., C P F A):\nSequence: ").strip()
    sequence = [tok.strip().upper() for tok in raw.split() if tok.strip()]

    final_state, flag = simulate(sequence, verbose=True)
    verdict = classify_denial(sequence, final_state, flag)

    if verdict == "Access Granted":
        # find zone name
        zone = next(z for z, p in ZONES.items() if p == sequence)
        print(f"\n✅ {verdict} to {zone} (final state {final_state})")
    else:
        print(f"\n❌ {verdict}")

if __name__ == "__main__":
    main()
