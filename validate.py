import csv, json, sys, argparse

VALID_STAGE = {"received","processing","shipped","complete"}
VALID_STATUS = {"open","pending","closed"}

def validate(records):
    flags = []
    for r in records:
        f = []
        if not r.get("run_id"):                       f.append("missing_run_id")
        if r.get("stage") not in VALID_STAGE:         f.append("unknown_stage")
        if r.get("status") not in VALID_STATUS:       f.append("unknown_status")
        if r.get("status") in (None,""):              f.append("missing_status")
        try:
            d = int(r.get("duration_seconds"))
            if d < 0:                                 f.append("negative_duration")
        except Exception:
            f.append("invalid_duration")
        r["validation_flags"] = f
        if f: flags.append((r.get("run_id"), f))
    return records, flags

def load(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8-sig") as fh:
            return json.load(fh)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--label", default="RUN")
    a = ap.parse_args()
    try:
        records = load(a.input)
    except Exception as e:
        print(f"{a.label}: ERROR cannot read input: {e}")
        sys.exit(1)
    if not records:
        print(f"{a.label}: ERROR input empty (0 records)")
        sys.exit(1)
    records, flags = validate(records)
    with open(a.output, "w", encoding="utf-8") as fh:
        json.dump(records, fh, indent=2)
    print(f"{a.label}: {len(records)} records validated, {len(flags)} flagged")
    for rid, f in flags:
        print(f"{a.label}: FLAG {rid} -> {f}")
    sys.exit(0 if not flags else 2)

if __name__ == "__main__":
    main()