from typing import List

def parse_ports(s: str) -> List[int]:
    out = []
    for part in s.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-', 1)
            out.extend(list(range(int(a), int(b) + 1)))
        else:
            if part:
                out.append(int(part))
    return sorted(set(out))
