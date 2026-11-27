# Repair only what cannot change the meaning; reject the rest with an error the model can act on.
import ast, difflib, json, re

TOOLS = {
    "lookup":  {"required": ["topic"], "properties": {"topic": {"type": "string"}}},
    "convert": {"required": ["value", "unit_from", "unit_to"],
                "properties": {"value": {"type": "number"}, "unit_from": {"type": "string", "enum": ["m", "ft", "km", "mi"]},
                               "unit_to": {"type": "string", "enum": ["m", "ft", "km", "mi"]}}},
}

def repair_json(raw):
    """Return (obj, repairs). Only lossless fixes: code fence, leading/trailing text, trailing comma, python literal."""
    repairs, text = [], raw.strip()
    try: return json.loads(text), repairs
    except ValueError: pass
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\s*|\s*```$", "", text).strip(); repairs.append("code_fence")
    start = text.find("{")
    if start > 0: text = text[start:]; repairs.append("leading_text")
    try: obj, end = json.JSONDecoder().raw_decode(text)
    except ValueError:
        no_comma = re.sub(r",\s*([}\]])", r"\1", text)
        try: obj, end = json.JSONDecoder().raw_decode(no_comma); text = no_comma; repairs.append("trailing_comma")
        except ValueError:
            try: obj, end = ast.literal_eval(text), len(text); repairs.append("python_literal")   # literals only, never runs code
            except (ValueError, SyntaxError): return None, ["bad_json"]
    if text[end:].strip() and "trailing_text" not in repairs: repairs.append("trailing_text")
    return obj, repairs

def validate(tool, args):
    spec, errs = TOOLS[tool], []
    if not isinstance(args, dict): return args, ["arguments must be a JSON object"]
    args = dict(args)
    for k in spec["required"]:
        if k not in args: errs.append(f"missing required argument {k!r}")
    for k, v in list(args.items()):
        p = spec["properties"].get(k)
        if p is None: errs.append(f"unexpected argument {k!r}; allowed: {sorted(spec['properties'])}"); continue
        if p["type"] == "number" and isinstance(v, str):
            try: args[k] = v = float(v)                                  # lossless only if it parses exactly
            except ValueError: pass
        if p["type"] == "number" and (isinstance(v, bool) or not isinstance(v, (int, float))): errs.append(f"{k!r} must be a number")
        if p["type"] == "string" and not isinstance(v, str): errs.append(f"{k!r} must be a string")
        if "enum" in p and v not in p["enum"]: errs.append(f"{k!r} must be one of {p['enum']}, got {v!r}")
    return args, errs

def check_call(name, raw):
    if name not in TOOLS:
        near = difflib.get_close_matches(name, TOOLS, n=1)
        return None, f"unknown tool {name!r}." + (f" Did you mean {near[0]!r}?" if near else f" Available: {sorted(TOOLS)}"), []
    obj, repairs = repair_json(raw)
    if obj is None: return None, "arguments are not valid JSON. Send one JSON object, e.g. " + json.dumps({k: "..." for k in TOOLS[name]["required"]}), repairs
    args, errs = validate(name, obj)
    return (None, f"invalid arguments for {name}: " + "; ".join(errs), repairs) if errs else (args, None, repairs)

CASES = [("lookup", '{"topic": "K2"}'), ("lookup", '```json\n{"topic": "K2"}\n```'), ("lookup", 'Sure: {"topic": "K2"} calling now'),
         ("lookup", '{"topic": "K2",}'), ("lookup", "{'topic': 'K2'}"), ("convert", '{"value": "8611", "unit_from": "m", "unit_to": "ft"}'),
         ("convert", '{"value": "about 8611", "unit_from": "m", "unit_to": "ft"}'), ("convert", '{"value": 1, "unit_from": "metres", "unit_to": "ft"}'),
         ("lookup", '{"topic": "K2", "lang": "en"}'), ("lookup", "topic=K2"), ("look_up", "{}"), ("lookup", "{'topic': __import__('os').getcwd()}")]
for name, raw in CASES:
    args, err, rep = check_call(name, raw)
    print(f"{raw[:38]!r:42} {'RUN ' + json.dumps(args) if args else 'REJECT'} {rep if rep else ''}")
    if err: print("     ->", err)
