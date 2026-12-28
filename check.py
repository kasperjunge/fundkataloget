"""Kontrollér v15-annoteringer uden at slå op i andre tekster."""

import json
from pathlib import Path

schema = json.loads(Path(__file__).with_name("schema.json").read_text(encoding="utf-8"))


def norm(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Forventede tekst med indhold")
    return " ".join(text.split())


def attrs(kind, values, body):
    rules = schema[kind]["attrs"]
    if not isinstance(values, dict) or not values.keys() <= rules.keys():
        raise ValueError(f"Ugyldige felter for {kind}")
    for field, (low, high, categories) in rules.items():
        answers = values.get(field, [])
        if not isinstance(answers, list):
            answers = [answers]
        if len(answers) < low or (high != "unlimited" and len(answers) > high):
            raise ValueError(f"Forkert antal svar i {kind}.{field}")
        for answer in answers:
            if categories:
                if answer not in categories:
                    raise ValueError(f"Ukendt kategori i {kind}.{field}")
            elif norm(answer) not in body:
                raise ValueError(f"Citat mangler i teksten for {kind}.{field}")


def validate(record, texts):
    if not isinstance(record, list) or len(record) != 4:
        raise ValueError("Forventede [id, omtaler, relationer, flag]")
    key, mentions, edges, flags = record
    if not isinstance(key, str) or key not in texts:
        raise ValueError("Ukendt tekst-id")
    body = texts[key]
    if not all(isinstance(part, list) for part in (mentions, edges, flags)):
        raise ValueError("Omtaler, relationer og flag skal være lister")
    seen = set()
    for m in mentions:
        if not isinstance(m, list) or not 2 <= len(m) <= 4:
            raise ValueError("Ugyldig omtale")
        kind, quote = m[0], norm(m[1])
        if kind not in schema or "from" in schema[kind]:
            raise ValueError("Ukendt omtaletype")
        n = m[3] if len(m) == 4 else 1
        if type(n) is not int or not 1 <= n <= body.count(quote):
            raise ValueError("Citat eller forekomst findes ikke")
        if (kind, quote, n) in seen:
            raise ValueError("Gentaget omtale, angiv forekomst")
        seen.add((kind, quote, n))
        attrs(kind, m[2] if len(m) >= 3 else {}, body)

    links = set()
    for edge in edges:
        if not isinstance(edge, list) or not 3 <= len(edge) <= 4:
            raise ValueError("Ugyldig relation")
        kind, a, b = edge[:3]
        if kind not in schema or "from" not in schema[kind]:
            raise ValueError("Ukendt relationstype")
        for index, side in [(a, "from"), (b, "to")]:
            if type(index) is not int or not 1 <= index <= len(mentions):
                raise ValueError("Relation peger på en ukendt omtale")
            endpoint = mentions[index - 1][0]
            accepted = schema[kind][side]
            if endpoint not in accepted and not (
                endpoint in ("anlaeg", "genstand") and "levn" in accepted
            ):
                raise ValueError(f"Ugyldigt endepunkt for {kind}")
        if a == b or (kind, a, b) in links:
            raise ValueError("Gentaget relation eller selvreference")
        links.add((kind, a, b))
        attrs(kind, edge[3] if len(edge) == 4 else {}, body)
    for flag in flags:
        if not isinstance(flag, list) or len(flag) != 3:
            raise ValueError("Ugyldigt flag")
        kind, quote, reason = flag
        if kind not in ("unsure", "nothing_fits") or norm(quote) not in body:
            raise ValueError("Ugyldigt flag eller citat")
        norm(reason)
    return key


def load(path, texts=None):
    records = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            row = json.loads(line)
            if texts is None:
                key = row["id"]
                if not isinstance(key, str) or not key.strip():
                    raise ValueError("Tekst-id skal være en ikke-tom streng")
                row = norm(row["text"])
            else:
                key = validate(row, texts)
            if key in records:
                raise ValueError("Gentaget tekst-id")
            records[key] = row
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"{path.name}, linje {number} – {exc}") from exc
    if not records or (texts is not None and records.keys() != texts.keys()):
        raise ValueError(f"{path.name} skal indeholde ét svar pr. tekst")
    return records
