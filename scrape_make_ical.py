#!/usr/bin/env python3
"dtend": end_local,
"summary": title,
"location": location,
"description": description,
})
# De‑duplicate by UID (keep earliest)
uniq = {}
for e in events:
uniq.setdefault(e["uid"], e)
return list(uniq.values())




def to_ics(events):
def fmt(dtobj):
# RFC5545 with TZID
return dtobj.strftime("%Y%m%dT%H%M%S")
lines = [
"BEGIN:VCALENDAR",
"VERSION:2.0",
"PRODID:-//AEK Betsson BC Unofficial//EN",
"CALSCALE:GREGORIAN",
"METHOD:PUBLISH",
"X-WR-CALNAME:AEK Betsson BC (Unofficial)",
"X-WR-TIMEZONE:Europe/Athens",
]
for e in sorted(events, key=lambda x: x['dtstart']):
lines += [
"BEGIN:VEVENT",
f"UID:{e['uid']}",
f"DTSTAMP:{fmt(dt.datetime.now(dt.timezone.utc))}Z",
f"DTSTART;TZID=Europe/Athens:{fmt(e['dtstart'])}",
f"DTEND;TZID=Europe/Athens:{fmt(e['dtend'])}",
f"SUMMARY:{e['summary']}",
f"LOCATION:{e['location']}",
f"DESCRIPTION:{e['description']}",
"END:VEVENT",
]
lines.append("END:VCALENDAR")
return "\r\n".join(lines) + "\r\n"




def main(out_path: str = "aek-betsson-bc.ics"):
all_lines = []
for url in PRIMARY_URLS:
try:
lines = fetch_text_blocks(url)
all_lines.extend(lines)
except Exception as e:
print(f"WARN: failed {url}: {e}", file=sys.stderr)
events = parse_entries(all_lines)
ical = to_ics(events)
with open(out_path, "w", encoding="utf-8") as f:
f.write(ical)
print(f"Wrote {out_path} with {len(events)} events")


if __name__ == "__main__":
out = sys.argv[1] if len(sys.argv) > 1 else "aek-betsson-bc.ics"
main(out)
