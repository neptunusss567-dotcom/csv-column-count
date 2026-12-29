# CSV column count: a quote toggles quoted state anywhere in the line;
# a doubled quote inside quotes is one literal quote; commas outside
# quotes separate fields. Lines split on LF only, never stripped.
import os


def count_fields(line):
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < n and line[i + 1] == '"':
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            fields += 1
        i += 1
    return fields


def main():
    names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    out = "\n".join(str(count_fields(line)) for line in lines)
    if out:
        out += "\n"
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)


if __name__ == "__main__":
    main()
