"""An existing node's kget (AMOS 'kget' / MO dump, .txt or .log) uploaded next to the RF workbook.

Used where the plan only names a running node (MP_Vi 5G layer addition: the site's FDD baseband LO0x<site> that the
new NR baseband NO01<site> is added next to): the kget gives that node's name, baseband, uplink port, eNB id, current
IPv4 transport, cells and radios, so the RF template carries both nodes.

Only the MO classes a mapping reads are kept (a kget is 30+ MB). Attribute lines are 'name   value'; a list or struct
attribute is followed by ' >>> name = value' / ' >>> 2.member = value' lines, kept as a list under the attribute
(refs) and as the bare member name (struct members such as productData's productName).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

#: classes kept (last RDN of the MO)
KEEP = {
    "ManagedElement", "ENodeBFunction", "EUtranCellFDD", "EUtranCellTDD", "SectorCarrier",
    "SectorEquipmentFunction", "RfBranch", "FieldReplaceableUnit", "RiLink", "VlanPort", "EthernetPort",
    "InterfaceIPv4", "AddressIPv4", "InterfaceIPv6", "AddressIPv6", "NextHop", "Dst",
}
#: at most this many bytes are read to decide whether a file is a kget
_SNIFF = 400_000

_ATTR = re.compile(r"^([A-Za-z][\w.]*?)(?:\[\d+\])?(?:\s+(.*))?$")
_MEMBER = re.compile(r"^\s*>>>\s*(?:\d+\.)?([\w]+)\s*=\s*(.*)$")


@dataclass
class Kget:
    node: str
    path: Path
    mos: dict[str, dict] = field(default_factory=dict)       # 'Transport=1,VlanPort=LTE_CP' -> attributes

    # -- lookups -------------------------------------------------------------

    def of_class(self, cls: str) -> dict[str, dict]:
        """MOs whose last RDN is `cls`, by their path below ManagedElement."""
        return {dn: a for dn, a in self.mos.items() if dn.rsplit(",", 1)[-1].split("=", 1)[0] == cls}

    def get(self, dn: str, attr: str):
        return self.mos.get(dn, {}).get(attr)

    @staticmethod
    def rdn_value(ref, cls: str):
        """'...,EthernetPort=TN_E' -> 'TN_E' for cls 'EthernetPort'."""
        m = re.search(r"(?:^|,)%s=([^,\s]+)" % re.escape(cls), str(ref or ""))
        return m.group(1) if m else None

    def short(self, ref) -> str:
        """A reference as the path below ManagedElement."""
        return re.sub(r"^.*?ManagedElement=[^,]+,", "", str(ref or "").strip())


def _value(text):
    text = (text or "").strip()
    # enum values come as '1 (ENABLED)'; the number is what a script needs, the label is dropped
    m = re.match(r"^(-?\d+) \([A-Z_0-9]+\)$", text)
    return m.group(1) if m else text


def looks_like_kget(path: Path) -> bool:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            head = f.read(_SNIFF)
    except OSError:
        return False
    return "ManagedElement=" in head and re.search(r"^MO\s+\S*ManagedElement=", head, re.M) is not None


def load_kget(path: Path) -> Kget | None:
    """Parse the MO blocks of the classes in KEEP; None when the file holds no ManagedElement."""
    node, mos, cur, last_attr = None, {}, None, None
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if line.startswith("MO "):
                dn = line[3:].strip()
                m = re.search(r"ManagedElement=([^,\s]+)", dn)
                if not m:
                    cur = None
                    continue
                node = node or m.group(1)
                rel = dn[m.end():].lstrip(",")
                cls = (rel.rsplit(",", 1)[-1].split("=", 1)[0]) if rel else "ManagedElement"
                cur = mos.setdefault(rel, {}) if cls in KEEP else None
                last_attr = None
                continue
            if cur is None or not line.strip() or line.startswith(("=", "Proxy Id", "-")):
                continue
            if line.lstrip().startswith(">>>"):
                m = _MEMBER.match(line)
                if not m:
                    continue
                name, value = m.group(1), _value(m.group(2))
                if last_attr and name == last_attr:
                    cur.setdefault(last_attr + "[]", []).append(value)        # list attribute
                else:
                    cur.setdefault(name, value)                               # struct member
                continue
            if line[0].isspace():
                continue
            m = _ATTR.match(line)
            if m:
                last_attr = m.group(1)
                cur[last_attr] = _value(m.group(2))
    return Kget(node=node, path=Path(path), mos=mos) if node else None


def discover_kgets(folder: Path) -> list[Kget]:
    """Every kget (.txt / .log) in `folder`."""
    out = []
    for p in sorted(list(Path(folder).glob("*.txt")) + list(Path(folder).glob("*.log"))):
        if p.name.startswith(("~$", ".")) or not looks_like_kget(p):
            continue
        k = load_kget(p)
        if k:
            out.append(k)
    return out


def kgets_for(site: str, kgets: list[Kget]) -> list[Kget]:
    """The kgets of nodes of `site` (Vi node names end with the site id: LO02IDMP103117)."""
    key = str(site or "").strip().upper()
    return [k for k in kgets if key and k.node.upper().endswith(key)]
