"""Build only domain rules. No client profiles or credentials as input."""
from collections import defaultdict
import json
from pathlib import Path
import re
import urllib.request

URL = "https://raw.githubusercontent.com/Jeliren/shadowrocket-russia-direct/main/direct-curated.list"
KINDS = {"DOMAIN": "domain", "DOMAIN-SUFFIX": "domain_suffix", "DOMAIN-KEYWORD": "domain_keyword"}
REQUIRED = {
    "manual": {"reddit.com", "redd.it", "rick-i-morty.net", "ya.ru"},
    "force": {"telegram.org", "t.me", "showip.net"},
    "domestic": {"ozon.ru", "wildberries.ru", "gosuslugi.ru", "sberbank.ru", "tbank.ru", "alfabank.ru", "vtb.ru"},
}


def parse(tag, text):
    fields = defaultdict(set)
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        kind, value = line.strip().split(",")
        key = KINDS[kind]
        if key == "domain_keyword":
            if tag != "manual" or value != "yandex":
                raise ValueError("unexpected keyword")
        elif tag == "domestic" and value == "yandex":
            pass
        elif len(value) > 253 or not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", value):
            raise ValueError("invalid domain")
        fields[key].add(value)
    if not REQUIRED[tag] <= fields["domain_suffix"]:
        raise ValueError(f"{tag}: missing required domains")
    if tag == "manual" and "yandex" not in fields["domain_keyword"]:
        raise ValueError("missing keyword")
    count = sum(map(len, fields.values()))
    if tag == "domestic" and not 2000 <= count <= 10000:
        raise ValueError("unexpected domain count")
    print(tag, count)
    return {k: sorted(v) for k, v in sorted(fields.items())}


def main():
    with urllib.request.urlopen(URL, timeout=30) as resp:
        data = resp.read(1000001)
    if len(data) > 1000000:
        raise ValueError("unexpected size")
    rules = {
        "manual": parse("manual", Path("direct.list").read_text()),
        "force": parse("force", Path("vpn.list").read_text()),
        "domestic": parse("domestic", data.decode()),
    }
    if set(rules["manual"]["domain_suffix"]) & set(rules["force"]["domain_suffix"]):
        raise ValueError("manual conflict")
    out = Path("dist")
    out.mkdir(exist_ok=True)
    for name, rule in rules.items():
        doc = {"version": 3, "rules": [rule]}
        (out / (name + ".json")).write_text(json.dumps(doc, indent=2) + "\n")


if __name__ == "__main__":
    main()
