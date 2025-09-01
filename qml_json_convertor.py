import json
import re

def remove_comments(qml):
    # Remove single-line and multi-line comments
    qml = re.sub(r'//.*', '', qml)
    qml = re.sub(r'/\*.*?\*/', '', qml, flags=re.DOTALL)
    return qml

def parse_block(lines, index=0):
    result = {}
    key = None

    while index < len(lines):
        line = lines[index].strip()

        if not line or line.startswith('//'):
            index += 1
            continue

        if "{" in line:
            key = line.split("{")[0].strip()
            child, index = parse_block(lines, index + 1)
            if key in result:
                if isinstance(result[key], list):
                    result[key].append(child)
                else:
                    result[key] = [result[key], child]
            else:
                result[key] = child

        elif "}" in line:
            return result, index + 1

        elif ":" in line:
            prop, val = line.split(":", 1)
            result[prop.strip()] = eval_value(val.strip())
            index += 1

        else:
            index += 1

    return result, index

def eval_value(val):
    # Attempt to convert to int, float, or keep string
    if val.startswith('"') and val.endswith('"'):
        return val[1:-1]
    elif val.startswith("'") and val.endswith("'"):
        return val[1:-1]
    elif val.lower() in ("true", "false"):
        return val.lower() == "true"
    else:
        try:
            return int(val)
        except ValueError:
            try:
                return float(val)
            except ValueError:
                return val  # Return as string or raw expression

def qml_to_json(qml_string):
    qml_string = remove_comments(qml_string)
    lines = qml_string.splitlines()
    parsed, _ = parse_block(lines)
    return json.dumps(parsed, indent=2)