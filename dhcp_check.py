import csv
import ipaddress
import sys
from collections import Counter

# Tên scope: (mạng, số địa chỉ cấp được = dải DHCP)
SCOPES = {
    "KeToan":    ("10.15.0.0/25",   117),  # .10 - .126
    "TuVanThue": ("10.15.0.128/27",  29),
    "Server":    ("10.15.0.160/27",  29),
    "HanhChinh": ("10.15.0.192/28",  13),
    "MayIn":     ("10.15.0.208/28",  13),
}

# Pre-parse networks once for efficiency
PARSED_SCOPES = {
    name: (ipaddress.ip_network(net), cap)
    for name, (net, cap) in SCOPES.items()
}


def scope_of(ip):
    for name, (network, _) in PARSED_SCOPES.items():
        if ip in network:
            return name
    return None


def main(path):
    used, bad = Counter(), []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            try:
                ip = ipaddress.ip_address(row["IPAddress"].strip())
            except (ValueError, KeyError):
                bad.append(row)
                continue
            s = scope_of(ip)
            if s:
                used[s] += 1
            else:
                bad.append(row)

    print(f"{'Scope':<12}{'Da cap':>8}{'Toi da':>8}{'Ty le':>8}  Canh bao")
    for name, (_, cap) in PARSED_SCOPES.items():
        pct = used[name] / cap * 100
        warn = "!!! TREN 80%" if pct > 80 else ""
        print(f"{name:<12}{used[name]:>8}{cap:>8}{pct:>7.1f}%  {warn}")

    if bad:
        print(f"\nBo qua {len(bad)} dong khong hop le hoac ngoai cac scope.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "leases.csv")