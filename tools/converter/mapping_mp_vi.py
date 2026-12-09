"""MP_Vi: Vi Madhya Pradesh's '2G and 4G RF Data and IP Plan' workbook.

The workbook (2026-12 issue) holds four kinds of site, each on its own tabs:

    new 4G site      '4G RF Data' (one row per cell, node LO01<NSS id>, key 'NSS ID') + 'ATOM Report' (one row
                     per site, CODE_IP_SERVICE_PLANNING_<tech>_<plane>_*, IPv6 OAM / S1, IPv4 Abis)
    L1800 site       '4G RF Data-L1800' - the same columns as '4G RF Data' (key 'NSS ID'); its IP is not planned
                     in this workbook
    5G layer add     '5G RF Data' (two-row header, one row per site, key 'SAP ID'): the gNB NO01<site> with its
                     NR n78 cells (Sec 1-3) and TDD L2300 / L2500 cells (Sec 1-6) + 'ATOM Report'. The site's
                     running FDD node LO0x<site> is converted only when its kget is uploaded with the
                     workbook (user 2026-12-09, see READS_KGETS)
    L900 layer add   '4G RF Data-L900' (one row per cell, key 'SAP ID'): L900 cells on the site's existing node
                     ('NodeId', e.g. LJHARG1, user 2026-12-07), '4G IP Plan-L900' (IPv4, S1-U / S1-MME / OMM
                     blocks under a banner, key 'SAP ID/GLOBAL ID'), '2G IP Plan-L900' (Abis), '2G RF Data-L900'
                     (baseband, key 'NSSID') and 'Layer Addition' (proposed baseband, key 'NSS ID')

The older inputs still convert: '2G & 4G RF Data and IP Plan.xlsx' ('4G RF Data' + 'ATOM Report') and
RF_DATA_5G.xlsx (its 'Sheet1' is the '5G RF Data' layout).

Sheets are selected by exact name: '4G RF Data' is also a fragment of '4G RF Data-L900' / '-L1800', whose
columns differ.

Equipment is not in the workbook, so Radio_HW, the SectorEquipmentFunction and the SectorCarrier ids follow the
MP builds of our Vi MP kgets (user 2026-12-07):
    FDD   the SEF / RiPort numbering of the MP 6631 node LO01IDMP108744 with RRU 2219 radios: L1800 F2n on S<n> /
          RRU-<n> / RiPort A-C, L900 F1n on S<12+n> / RRU-<12+n> / RiPort K-M, DATA_1; on a Baseband 5216 (L900
          layer addition, RiPorts A-F) the L900 radios take D-F
    TDD   as the gNB kgets NO01IDMP103723 / 107838 / 108331 / 102943: L2500 (B41, 40940 / 20 MHz) sector n on
          RRU-<9+n> / RiPort D-F, L2300 (B40, 39400 / 10 MHz) on RRU-<6+n> cascaded on the B41 radio's DATA_2;
          a 4th sector B41 RRU-23 on G with B40 RRU-20 behind it (108331), further sectors 24 / 21 on H, 25 / 22 on J;
          cell id 4n / 5n, 80 W, 4T4R
    NR    AIR 3255 B78AA AAS-S<cellLocalId>_N78 on RiPort A-C (SEF S<id>_N78), as on the same kgets

The bandwidth is written in kHz ('20 Mhz' -> 20000): the LTE tool puts dlChannelBandwidth straight into
channelBandwidth.
"""
from __future__ import annotations

import re

from .sitedata import SiteData
from . import vi_defaults

CIRCLE = "MP_Vi"

# The key is the NSS id, taken from the column named below, so no prefix
# stripping is wanted: it would only mangle an id that is already canonical.
STRIP_NODE_PREFIX = False
NUMERIC_SITE_IDS = False

#: The column naming the site, tried in this order: 'NSS ID' ('4G RF Data', '4G RF Data-L1800', 'Layer Addition'),
#: 'NSS_ID' (ATOM Report), 'SAP ID' ('5G RF Data', '4G RF Data-L900', RF_DATA_5G 'Sheet1'), 'SAP ID/GLOBAL ID'
#: (4G / 2G IP Plan-L900), 'NSSID' (2G RF Data-L900). Sheets carrying none of them name no sites, which keeps
#: G900_DT's bare 2G numbers ('3473') out of the site list.
KEY_COLUMNS = ("nss_id", "nss id", "sap id", "sap id/global id", "nssid")

# Sheet names, lower case (exact match, see the module docstring).
NEW_4G_SHEETS = ("4g rf data", "4g rf data-l1800")
L900_SHEETS = ("4g rf data-l900",)
FIVEG_SHEETS = ("5g rf data", "sheet1")
IP_SHEETS = ("atom report",)
L900_IP_SHEETS = ("4g ip plan-l900",)
ABIS_IP_SHEETS = ("2g ip plan-l900",)
L900_2G_SHEETS = ("2g rf data-l900",)
LAYER_SHEETS = ("layer addition",)
#: New 2G cells (OSS ID, cell name per sector, BSC, SARF lat/long), keyed on the VIL id - the RF sheets' 'Planning ID'
#: and the 5G sheet's '11 Digit' - not on the NSS id, so read from the whole workbook (SiteData.workbooks).
G900_SHEETS = ("g900_dt",)

#: NR cell values the 5G plan does not carry - the same on every Vi MP gNB kget (NO01IDMP103723 / NO01IDMP107838):
#: AIR 3255 B78AA, NRSectorCarrier = cellLocalId (SEF S<id>_N78), n78 623000 / 50 MHz, SSB 622080, 200 W, nRTAC 0 (NSA)
NR_DEFAULTS = {"Radio_Type": "AIR 3255 B78AA", "nRTAC": "0", "ssbFrequency": "622080", "arfcnDL": "623000",
               "arfcnUL": "623000", "bSChannelBwDL/UL": "50", "configuredMaxTxPower": "200000"}
NR_PORTS = "ABC"

CONFIGURATION_IN_NODE = "LTE"

#: A 5G layer addition can come with the kget of the site's running FDD node (LO0x<site>, the plan's 'present BB',
#: user 2026-12-09): that node gets its own rows (Site_Basic, Radio_HW and its FDD cells from the kget) marked
#: LTE_Existing - the LTE tool makes its full commissioning + remote integration scripts, the IPv4 -> IPv6 migration
#: and the EN-DC anchor script. Its 4G OAM / S1-C / S1-U of the 5G order are its IPv6; the IPv4 side (dual stack) only
#: when the plan has the 4G IPv4 - without it the node goes IPv6-only (user 2026-12-09); TDD cells on it move to the
#: gNB node NO01<site>.
READS_KGETS = True
EXISTING_CONFIGURATION = "LTE_Existing"
#: TDD band of a kget cell by EARFCN: B40 (2300) / B41 (2500)
TDD_EARFCN = {"t2300": (38650, 39649), "t2500": (39650, 41589)}

#: NR_X2CP VLAN of the gNB node (LTE tool mp_vi_nr_scripts), after NR_ENDC_GW
#: BSC (Site_Basic) and GSM_Sector_Name (LTE-CELL): the LTE tool's MP_Vi GSM part on the L900 radios, from G900_DT
#: The gNB's EN-DC anchor (running FDD baseband, '5G RF Data' present BB) goes in the template's own Anchor columns
#: of the gNB row (_gnb_fdd_behind): Anchor Gnb ID = anchor eNodeB name, Anchor_ENDC_IP / _GW = its S1-C (X2) IPv6,
#: Anchor NR IP = its S1-U IPv6 - no extra columns.
EXTRA_COLUMNS = {"Site_Basic": (("NR_ENDC_vlan", "NR_ENDC_GW"), "BSC"), "LTE-CELL": ("GSM_Sector_Name", ("No Of TRX", "GSM_Sector_Name"))}
SCRIPT_REQUIRED = "YES"

#: gNB node: baseband and transport port as the MP gNB kgets (NO01IDMP103723 RAN Processor 6655; TN_IDL_B on
#: NO01IDMP107838 / 108331 / 102943). The real BBU of an existing NO01 is in the ENM BBU dump, not in this workbook.
#: NO01 port towards the running FDD baseband it carries (bridges + local link), as NO01INMP603547 / NO01IDMP107838
GNB_BRIDGE_PORT = "TN_IDL_C"

GNB_SITE_BASIC = {**vi_defaults.SITE_BASIC, "BB_Type": "6655", "tnPortId": "TN_IDL_B"}

#: FDD radio per layer: radio, SEF / RRU / SectorCarrier number = unit base + sector, baseband RiPort per sector
FDD_RADIO = {
    "L1800": {"Radio_Type": "RRU 2219 B3", "unit_base": 0, "RiPort_BB": "ABCD", "power": "80000"},
    "L900": {"Radio_Type": "RRU 2219 B0A", "unit_base": 12, "RiPort_BB": "KLMN", "power": "40000"},
}
#: Baseband 5216 has RiPorts A-F; its L1800 radios already use A-C
FDD_PORTS_5216 = {"L1800": "ABC", "L900": "DEF"}

#: TDD carrier per plan block ('TDD Cell id T2300' / 'T2500'): band, EARFCN, bandwidth (kHz), cell id = base + sector
TDD_LAYER = {
    "t2300": {"band": "B40", "earfcndl": "39400", "bw": "10000", "cell_base": 40,
              "Radio_Type": "Radio 4412 B40", "unit_base": 6},
    "t2500": {"band": "B41", "earfcndl": "40940", "bw": "20000", "cell_base": 50,
              "Radio_Type": "Radio 4412 B41", "unit_base": 9},
}
TDD_PORTS = "DEF"
#: sectors beyond 3, in order: (B41 unit, B40 unit, baseband RiPort of the B41 radio) - 108331: T25 RRU-23 on G, T15 RRU-20
TDD_EXTRA_SECTORS = [(23, 20, "G"), (24, 21, "H"), (25, 22, "J")]
TDD_CELL = {"configuredMaxTxPower": "80000", "noOfTxAntennas": "4", "noOfRxAntennas": "4"}

#: Columns nothing in these sources can fill, with the reason. Surfaced by
#: the API as `empty_columns` so the gap is visible before the output is used
#: to generate scripts.
_NO_5G = "No 5G layer planned, or the gNB is not in the ATOM report yet."
_NO_IP = "This node is not in the ATOM report / IP plan (L1800 tab and some 5G sites have no IP yet)."

UNMAPPED = {
    "Site_Basic": {
        "ENM": "The ATOM report names the vendor, not the managing ENM.",
        "Anchor_ENDC_IP": "Only a gNB next to a running FDD baseband (5G plan 'present BB') has an anchor.",
        "Anchor_ENDC_GW": "Only a gNB next to a running FDD baseband (5G plan 'present BB') has an anchor.",
        "Anchor Gnb ID": "Only a gNB next to a running FDD baseband (5G plan 'present BB') has an anchor.",
        "Anchor NR IP": "Only a gNB next to a running FDD baseband (5G plan 'present BB') has an anchor.",
        "NR_PORT": "Transport port naming is not in the ATOM report (the LTE tool uses tnPortId).",
        "NR_vlan": _NO_5G, "NR_IP": _NO_5G, "NR_GW": _NO_5G,
        "NR_ENDC_vlan": _NO_5G, "NR_ENDC_IP": _NO_5G, "NR_ENDC_GW": _NO_5G,
        **{c: _NO_IP for c in ("OAM_vlan", "OAM_IP", "OAM_GW", "LTE_S1_vlan", "LTE_S1_IP", "LTE_S1_GW",
                               "LTE_UP_vlan", "LTE_UP_IP", "LTE_UP_GW", "ABIS_vlan", "ABIS_IP", "ABIS_GW")},
        **{c: "IPv4 side (dual stack) only where the plan has the 4G IPv4: a new 4G node, or a 5G site's running FDD node "
              "(its kget uploaded with the workbook); never on the gNB node."
           for c in ("LTE_S1_IP_V4", "LTE_S1_GW_V4", "LTE_UP_IP_V4", "LTE_UP_GW_V4")},
        "BSC": "No new G900 cell for this site on G900_DT.",
        "Bridge_CP_vlan": "No running FDD baseband behind the gNB, or no 4G plane in the ATOM report.",
        "Bridge_UP_vlan": "No running FDD baseband behind the gNB, or no 4G plane in the ATOM report.",
        "Bridge_OAM_vlan": "No running FDD baseband behind the gNB, or no 4G plane in the ATOM report.",
        "Bridge_ABIS_vlan": "No running FDD baseband behind the gNB, or no 2G BTS plane in the ATOM report.",
        "PTP_GM_IP": "The PTP grandmaster is not in these sources.",
        "BSC_Broker_IP": "The BSC broker address is not in these sources.",
    },
    "Radio_HW": {"*": "No cells with a known layer for this site."},
    "LTE-CELL": {
        "*": "No 4G cells are planned on this node.",
        "Latitude": "Only G900_DT carries coordinates and this site's VIL id is not on it.",
        "Longitude": "Only G900_DT carries coordinates and this site's VIL id is not on it.",
        "GSM_Sector_Name": "No new G900 cell for this sector on G900_DT (only L900 cells carry GSM).",
        "No Of TRX": "No G900_DT TRX for this sector, or not a GSM (L900) cell - blank = the default Trx.",
        "tac": "The 5G plan gives no TAC for the TDD cells of the gNB.",
    },
    "NR-CELL": {
        "*": _NO_5G,
        "Latitude": "Only G900_DT carries coordinates and this site's VIL id ('11 Digit') is not on it.",
        "Longitude": "Only G900_DT carries coordinates and this site's VIL id ('11 Digit') is not on it.",
        "SetID": "Not in the 5G plan.",
    },
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def _norm(name) -> str:
    return " ".join(str(name).split()).lower()


def _rows(data: SiteData, fragments: tuple[str, ...], exact: bool = False) -> list[tuple[dict, str]]:
    """This site's rows on the matching sheets, as {column name: value}.

    Returns (row, sheet label) so a builder can record where a value came from.
    Column names are lower-cased because the same field is spelled 'Site ID',
    'Site_id' and 'site name' across the three RF sheets. `exact`: the sheet name
    (lower case, whitespace collapsed) must be one of `fragments`.
    """
    out = []
    hits = ([h for h in data.hits if _norm(h.sheet.name) in fragments] if exact
            else data.sheets_matching(*fragments))
    for hit in hits:
        # a column under a banner is also reachable as '<banner>|<name>' ('5g cell id|sec 1'), whitespace collapsed
        index = {}
        for c in hit.sheet.columns:
            name = _norm(c.name)
            index.setdefault(name, c.index)
            if getattr(c, "group", None):
                index.setdefault("%s|%s" % (_norm(c.group), name), c.index)
        for r in hit.rows:
            out.append((
                {name: (r[i] if i < len(r) else None) for name, i in index.items()},
                hit.label,
            ))
    return out


def _sheet(data: SiteData, names: tuple[str, ...]) -> list[dict]:
    """This site's rows on the sheets named exactly `names`."""
    return [row for row, _label in _rows(data, names, exact=True)]


def _get(row: dict, *names: str):
    """First non-empty value under any of `names` (case-insensitive)."""
    for n in names:
        v = row.get(n.strip().lower())
        if v is not None and str(v).strip() != "" and str(v).strip().upper() != "#N/A":
            return str(v).strip()
    return None


def _int(value):
    """'21.0' -> '21'. Excel hands every number back as a float."""
    if value is None:
        return None
    s = str(value).strip()
    try:
        f = float(s)
    except ValueError:
        return s
    return str(int(f)) if f.is_integer() else s


def _bandwidth_khz(value):
    """'20 Mhz' / '5 MHz' / '20' -> '20000' / '5000'; a value already in kHz is kept."""
    if value is None:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)", str(value))
    if not m:
        return None
    n = float(m.group(1))
    return str(int(n * 1000)) if n <= 100 else str(int(n))


def _bb_type(text):
    """'Baseband 5216-1' / 'BB6630' / 'RAN Processor 6655' -> '5216' / '6630' / '6655'."""
    m = re.search(r"(\d{4})", str(text or ""))
    return m.group(1) if m else None


def prefix_length(subnet):
    """A subnet as the '/n' the template carries.

    The ATOM report writes both families as a length with the slash already on
    it ('/126', '/30'); DEL_Vi's plan writes the length bare ('126') and IPv4
    subnets as a dotted mask ('255.255.255.252'). All three are accepted: the
    slash is stripped, and a mask is the count of its set bits, so
    255.255.255.240 -> 28, .248 -> 29, .252 -> 30 - the whole rule, no table
    needed. Anything unrecognised returns None so the address is emitted bare
    rather than with a wrong prefix.
    """
    if subnet is None:
        return None
    text = str(subnet).strip().lstrip("/").strip()
    if not text:
        return None
    if "." in text:
        octets = text.split(".")
        if len(octets) != 4:
            return None
        try:
            values = [int(o) for o in octets]
        except ValueError:
            return None
        if any(v < 0 or v > 255 for v in values):
            return None
        bits = "".join(f"{v:08b}" for v in values)
        # A valid mask is set bits then clear bits; a non-contiguous one is a
        # data error and guessing a length from it would be worse than nothing.
        if "01" in bits:
            return None
        return str(bits.count("1"))
    length = _int(text)
    if length is None or not length.isdigit():
        return None
    return length if 0 <= int(length) <= 128 else None


def _with_prefix(address, subnet):
    """'2400:…:34da' + '126' -> '2400:…:34da/126'.

    Site_Basic carries the prefix on the address and 01_SiteBasic renders it
    straight into the Address MO, so the two are joined here.
    """
    if address is None:
        return None
    address = str(address).strip()
    if not address:
        return None
    length = prefix_length(subnet)
    return f"{address}/{length}" if length else address


#: Which IP family each Site_Basic transport field is planned in.
#:
#: MP is uniform where DEL_Vi is not: OAM, S1-C and S1-U are planned in IPv6,
#: Abis always in IPv4. Declared rather than inferred, because the ATOM report
#: fills the IPv4 columns for those three planes as well and "whichever family
#: has a value" would silently take the IPv4 address.
#:
#: The VLAN is numbered in the IPv4 column for S1-C and S1-U - the report has no
#: _VLAN_IPV6 for them at all - so `_plane` falls back to the other family for
#: the VLAN only. 4G OAM carries both and they agree.
#:
#:   plane -> (vlan family, address/gateway/subnet family)
PLANE_FAMILIES = {
    ("2g", "bts"): ("ipv4", "ipv4"),      # Abis: IPv4 always
    ("4g", "oam"): ("ipv6", "ipv6"),
    ("4g", "s1c"): ("ipv6", "ipv6"),
    ("4g", "s1u"): ("ipv6", "ipv6"),
    ("5g", "oam"): ("ipv6", "ipv6"),
    ("5g", "s1c"): ("ipv6", "ipv6"),
    ("5g", "s1u"): ("ipv6", "ipv6"),
}


def _plane(ip_row: dict, tech: str, plane: str) -> tuple:
    """(vlan, address/prefix, gateway) for one transport plane.

    Families come from PLANE_FAMILIES. The other family is used only as a
    fallback when the planned one is blank, so a plan that fills just one side
    still converts rather than emitting nothing.
    """
    stem = f"code_ip_service_planning_{tech}_{plane}"
    vlan_family, addr_family = PLANE_FAMILIES.get((tech, plane), ("ipv4", "ipv4"))
    other = "ipv4" if addr_family == "ipv6" else "ipv6"

    vlan = _get(ip_row, f"{stem}_vlan_{vlan_family}",
                f"{stem}_vlan_{'ipv6' if vlan_family == 'ipv4' else 'ipv4'}")

    address = _get(ip_row, f"{stem}_ip_{addr_family}")
    subnet = _get(ip_row, f"{stem}_subnet_{addr_family}")
    gateway = _get(ip_row, f"{stem}_gw_{addr_family}")
    if not address:
        address = _get(ip_row, f"{stem}_ip_{other}")
        subnet = _get(ip_row, f"{stem}_subnet_{other}")
        gateway = _get(ip_row, f"{stem}_gw_{other}")

    return (_int(vlan), _with_prefix(address, subnet), gateway)


def _plane_in(ip_row: dict, tech: str, plane: str, family: str) -> tuple:
    """(address/prefix, gateway) for one plane in one named IP family.

    `_plane` answers "the planned family, whatever that is"; this answers "this
    family, specifically", with no fallback to the other one -- a blank here
    means the plan genuinely has no address of that family, and a substituted
    IPv6 address would be worse than an empty cell.

    MP needs both: S1-C and S1-U are planned in IPv6 and carried in LTE_S1_IP /
    LTE_UP_IP, while the dual-stack script also configures the IPv4 side of the
    same two planes from the *_V4 columns.
    """
    stem = f"code_ip_service_planning_{tech}_{plane}"
    address = _get(ip_row, f"{stem}_ip_{family}")
    subnet = _get(ip_row, f"{stem}_subnet_{family}")
    gateway = _get(ip_row, f"{stem}_gw_{family}")
    return (_with_prefix(address, subnet), gateway)


def _atom(data: SiteData, tech: str = "4g") -> dict:
    """The site's ATOM report row for `tech`: one NSS id can have a 4G order and a 5G layer-addition order with
    different VLANs / addresses (INMP602213: '4G-NewSite' 1821 / 2421 / 1421 / 1121, '5G-LayerAddition' 3762 / 3662 /
    3562 / 1262) - the gNB and the FDD node it carries take the 5G order's, a new 4G node the 4G order's."""
    rows = _sheet(data, IP_SHEETS)
    if not rows:
        return {}
    five = [r for r in rows if str(_get(r, "project_name") or "").upper().startswith("5G")]
    other = [r for r in rows if r not in five]
    pick = (five or other) if tech == "5g" else (other or five)
    return pick[0]


def _atom_transport(ip: dict) -> dict:
    """Site_Basic 4G transport (OAM / S1-C / S1-U IPv6 + their IPv4 side, Abis IPv4) from the ATOM report."""
    oam_vlan, oam_ip, oam_gw = _plane(ip, "4g", "oam")
    s1c_vlan, s1c_ip, s1c_gw = _plane(ip, "4g", "s1c")
    s1u_vlan, s1u_ip, s1u_gw = _plane(ip, "4g", "s1u")
    abis_vlan, abis_ip, abis_gw = _plane(ip, "2g", "bts")
    # The dual-stack script configures IPv4 alongside the IPv6 above, on the
    # same two planes, so both families are emitted for S1-C and S1-U.
    s1c_ip_v4, s1c_gw_v4 = _plane_in(ip, "4g", "s1c", "ipv4")
    s1u_ip_v4, s1u_gw_v4 = _plane_in(ip, "4g", "s1u", "ipv4")
    return {
        "OAM_vlan": oam_vlan, "OAM_IP": oam_ip, "OAM_GW": oam_gw,
        "LTE_S1_vlan": s1c_vlan, "LTE_S1_IP": s1c_ip, "LTE_S1_GW": s1c_gw,
        "LTE_S1_IP_V4": s1c_ip_v4, "LTE_S1_GW_V4": s1c_gw_v4,
        "LTE_UP_vlan": s1u_vlan, "LTE_UP_IP": s1u_ip, "LTE_UP_GW": s1u_gw,
        "LTE_UP_IP_V4": s1u_ip_v4, "LTE_UP_GW_V4": s1u_gw_v4,
        "ABIS_vlan": abis_vlan, "ABIS_IP": abis_ip, "ABIS_GW": abis_gw,
    }


def _nr_transport(ip: dict) -> dict:
    """MP Vi 5G (NO01IDMP103723 / 107838 / 108331): OAM on the 5G OAM plane (router NR_OM), NR_UP on 5G S1-U, NR_X2CP
    on 5G S1-C; the gNB's LTE_CP / LTE_UP (TDD cells) on the 4G S1-C / S1-U planes (::4:500 / ::4:600 on the kgets)."""
    nr_oam_vlan, nr_oam_ip, nr_oam_gw = _plane(ip, "5g", "oam")
    nr_up_vlan, nr_up_ip, nr_up_gw = _plane(ip, "5g", "s1u")
    nr_x2_vlan, nr_x2_ip, nr_x2_gw = _plane(ip, "5g", "s1c")
    return {"OAM_vlan": nr_oam_vlan, "OAM_IP": nr_oam_ip, "OAM_GW": nr_oam_gw,
            "NR_vlan": nr_up_vlan, "NR_IP": nr_up_ip, "NR_GW": nr_up_gw,
            "NR_ENDC_vlan": nr_x2_vlan, "NR_ENDC_IP": nr_x2_ip, "NR_ENDC_GW": nr_x2_gw}


def _l900_transport(data: SiteData) -> dict:
    """L900 layer addition: IPv4 S1-U / S1-MME / OMM from '4G IP Plan-L900' (one block per plane under a banner, the
    mask once under 'FD/TD'), Abis from '2G IP Plan-L900'. An IPv6 block is used when the plan fills it."""
    out = {}
    rows = _sheet(data, L900_IP_SHEETS)
    if rows:
        r = rows[0]
        mask = _get(r, "fd/td|subnet mask", "subnet mask")
        for col, banner, v6 in (("LTE_UP", "fd/td-s1-u", "fd/td-s1-u ipv6"), ("LTE_S1", "fd/td-s1-mme", "fd/td-s1-mme ipv6"),
                                ("OAM", "fd/td-omm", "fd/td-oam-ipv6")):
            ip6 = _get(r, f"{v6}|ipv6 e-nodeb ip")
            if ip6:
                vlan, ip, gw = (_get(r, f"{v6}|ipv6 vlan"), _with_prefix(ip6, _get(r, f"{v6}|ipv6 mask")),
                                _get(r, f"{v6}|ipv6 gw"))
            else:
                vlan, ip, gw = (_get(r, f"{banner}|vlan-id"), _with_prefix(_get(r, f"{banner}|e-node b ip"), mask),
                                _get(r, f"{banner}|gateway ip"))
            out.update({f"{col}_vlan": _int(vlan), f"{col}_IP": ip, f"{col}_GW": gw})
    abis = _sheet(data, ABIS_IP_SHEETS)
    if abis:
        a = abis[0]
        out.update({"ABIS_vlan": _int(_get(a, "vlan")),
                    "ABIS_IP": _with_prefix(_get(a, "local e-node b ip"), _get(a, "subnet mask")),
                    "ABIS_GW": _get(a, "gateway ip")})
    return out


def _layer_of(earfcndl, cell_name) -> str | None:
    """L1800 / L900 from the downlink EARFCN (band 3 / 8), else the cell name's layer digit (F2n / F1n)."""
    try:
        n = int(float(earfcndl))
        if 1200 <= n <= 1949:
            return "L1800"
        if 3450 <= n <= 3799:
            return "L900"
    except (TypeError, ValueError):
        pass
    m = re.search(r"F([12])\d$", str(cell_name or "").upper())
    return {"2": "L1800", "1": "L900"}.get(m.group(1)) if m else None


def _sector(cell_name) -> int | None:
    """Sector of a Vi cell name: its last digit ('LO01INMP606361F23' -> 3)."""
    m = re.search(r"(\d)$", str(cell_name or ""))
    return int(m.group(1)) if m else None


def _fdd_radio(layer, sector, bb_type):
    """(unit, RiPort_BB) of the FDD radio of a cell, None when the standard has no port for that sector."""
    std = FDD_RADIO.get(layer)
    if not std or not sector:
        return None
    ports = FDD_PORTS_5216[layer] if bb_type == "5216" else std["RiPort_BB"]
    if sector > len(ports):
        return None
    return str(std["unit_base"] + sector), ports[sector - 1]


def _g900(data: SiteData) -> dict:
    """G900_DT by VIL id: {vil: {"bsc", "lat", "lon", "cells": {sector: cell name}, "trx": {sector: G900 TRX count}}}."""
    out = {}
    for wb in getattr(data, "workbooks", None) or ():
        for sheet in wb.sheets:
            if _norm(sheet.name) not in G900_SHEETS:
                continue
            index = {}
            for c in sheet.columns:
                index.setdefault(_norm(c.name), c.index)
            for r in sheet.rows:
                row = {n: (r[i] if i < len(r) else None) for n, i in index.items()}
                vil = _get(row, "vil site id")
                if not vil:
                    continue
                site = out.setdefault(vil.upper(), {"bsc": None, "lat": None, "lon": None, "cells": {}, "trx": {}})
                site["bsc"] = site["bsc"] or _get(row, "bsc")
                site["lat"] = site["lat"] or _get(row, "sarf lat")
                site["lon"] = site["lon"] or _get(row, "sarf long")
                sector, cell = _int(_get(row, "sector")), _get(row, "cell name")
                if sector and cell:
                    site["cells"].setdefault(sector, cell)
                    if _int(_get(row, "trx")):
                        site["trx"].setdefault(sector, _int(_get(row, "trx")))
    return out


def _g900_site(data: SiteData, vil) -> dict:
    return _g900(data).get(str(vil).upper(), {}) if vil else {}


# --------------------------------------------------------------------------
# the site's nodes and cells
# --------------------------------------------------------------------------

def _fdd_cells(data: SiteData) -> list[dict]:
    """FDD cells of the site: '4G RF Data' / '4G RF Data-L1800' (new node) and '4G RF Data-L900' (existing node)."""
    cells = []
    for row in _sheet(data, NEW_4G_SHEETS):
        name = _get(row, "4g cell id", "4g cell name")
        if not name:
            continue
        cells.append({
            "node": _get(row, "4g site name"), "name": name, "kind": "new",
            "enbId": _int(_get(row, "enodeb id")), "earfcndl": _int(_get(row, "earfcndl")),
            "earfcnul": _int(_get(row, "earfcnul")), "bw": _bandwidth_khz(_get(row, "bandwidth")),
            "cellId": _int(_get(row, "cellid", "cell id")),
            "group": _int(_get(row, "physicallayercellidgroup")), "sub": _int(_get(row, "physicallayersubcellid")),
            "tac": _int(_get(row, "tac")), "rach": _int(_get(row, "rach rootsequence")),
            "power": _int(_get(row, "sector power")), "crsGain": _int(_get(row, "crs gain")),
            "cell_type": _get(row, "bucket"), "vil": _get(row, "planning id"),
        })
    for row in _sheet(data, L900_SHEETS):
        name = _get(row, "l900 cell name")
        if not name:
            continue
        cells.append({
            "node": _get(row, "nodeid"), "name": name, "kind": "l900",
            "enbId": _int(_get(row, "enb id")), "earfcndl": _int(_get(row, "earfcndl")),
            "earfcnul": _int(_get(row, "earfcnul")), "bw": _bandwidth_khz(_get(row, "bandwidth")),
            "cellId": _int(_get(row, "ci")),
            "group": _int(_get(row, "physicallayercellidgroup")), "sub": _int(_get(row, "physicallayersubcellid")),
            "tac": _int(_get(row, "tac")), "rach": _int(_get(row, "rachrootsequence")),
            "power": _int(_get(row, "sector power")), "crsGain": vi_defaults.CELL["crsGain"],
            "cell_type": None, "vil": _get(row, "planning id"),
        })
    return cells


def _l900_bb_type(data: SiteData):
    """Baseband of an L900 layer-addition node: '2G RF Data-L900' BB, else 'Layer Addition' BaseBand Proposed."""
    for row in _sheet(data, L900_2G_SHEETS):
        bb = _bb_type(_get(row, "bb"))
        if bb:
            return bb
    for row in _sheet(data, LAYER_SHEETS):
        bb = _bb_type(_get(row, "baseband proposed"))
        if bb:
            return bb
    return None


def _gnbs(data: SiteData) -> list[dict]:
    """The gNB rows of the 5G plan: node, gNB id, NR sectors, TDD sectors."""
    out = []
    for row in _sheet(data, FIVEG_SHEETS):
        node = _get(row, "5g site id", "gnodb name")
        if not node:
            continue
        nr = []
        for sec in (1, 2, 3):
            cell = _get(row, "5g cell id|sec %d" % sec)
            if not cell:
                continue
            local = _int(_get(row, "5g cell id numeric|sec %d" % sec))
            grp = _int(_get(row, "physicallayercellidgroup|sec %d" % sec))
            sub = _int(_get(row, "physicallayersubcellid|sec %d" % sec))
            try:
                pci = str(3 * int(grp) + int(sub))
            except (TypeError, ValueError):
                pci = None
            # the 2026-12 plan puts the NR RACH under a '5G' banner and the TDD one under 'TDD'
            rach = _int(_get(row, "5g|rach rootsequence sec%d" % sec, "rach rootsequence sec%d" % sec))
            nr.append({"sector": sec, "cell": cell, "local": local, "pci": pci, "rach": rach})
        tdd = []
        for sec in range(1, 7):
            cells = {key: _get(row, "tdd cell id %s|sec %d" % (key, sec)) for key in TDD_LAYER}
            if not any(cells.values()):
                continue
            tdd.append({"sector": sec, "cells": cells,
                        "group": _int(_get(row, "tdd_physicallayercellidgroup|sec %d" % sec)),
                        "sub": _int(_get(row, "tdd_physicallayersubcellid|sec %d" % sec)),
                        "rach": _int(_get(row, "tdd|rach rootsequence sec%d" % sec))})
        out.append({"node": node, "gnb_id": _int(_get(row, "gnb id", "gnodeb id")), "enm": _get(row, "enm"),
                    "sap": _get(row, "sap id", "site_id", "site id"), "vil": _get(row, "11 digit"),
                    "present_bb": _get(row, "on existing base band|4g l1800/l900 site id(present bb)",
                                       "4g l1800/l900 site id(present bb)"),
                    "nr": nr, "tdd": tdd})
    return out


def _tdd_radios(tdd_sectors) -> dict:
    """(TDD layer key, plan sector) -> (unit, RiPort_BB) as the MP gNB kgets: B41 on D-F, B40 behind it on DATA_2."""
    out, extra = {}, iter(TDD_EXTRA_SECTORS)
    for t in sorted(tdd_sectors, key=lambda t: t["sector"]):
        sec, cells = t["sector"], t["cells"]
        if sec <= 3:
            b41, b40, port = 9 + sec, 6 + sec, TDD_PORTS[sec - 1]
        else:
            nxt = next(extra, None)
            if nxt is None:
                print(f"MP_Vi: TDD sector {sec} - no free baseband RiPort in the standard, its radios are left out")
                continue
            b41, b40, port = nxt
        if cells.get("t2500"):
            out[("t2500", sec)] = (str(b41), port)
            if cells.get("t2300"):
                out[("t2300", sec)] = (str(b40), f"RRU-{b41},DATA_2")
        elif cells.get("t2300"):
            out[("t2300", sec)] = (str(b40), port)      # no B41 radio to cascade on: B40 on the baseband port
    return out


# --------------------------------------------------------------------------
# the running node of a 5G layer addition, from its kget
# --------------------------------------------------------------------------

def _plane_key(router_id) -> str:
    """'LTE_CP' / 'LTECP' -> 'LTECP' (Vi routers LTE_CP / LTE_UP / LTE_OM / GSM_ABIS, some nodes without '_')."""
    return re.sub(r"[^A-Z]", "", str(router_id or "").upper())


def _kget_transport(k) -> dict:
    """{'LTECP': {'ip': '100.x/30', 'gw': ..., 'vlan': ..., 'port': EthernetPort}, 'LTECP6': ...} - the running IPv4 (and
    any IPv6) of each router: the interface address, its default route's next hop, the VlanPort's VLAN / EthernetPort."""
    out = {}
    for fam in ("4", "6"):
        for dn, a in k.of_class(f"AddressIPv{fam}").items():
            router = k.rdn_value(dn, "Router")
            iface = dn.rsplit(",", 1)[0]
            vlan_port = k.rdn_value(k.get(iface, "encapsulation"), "VlanPort")
            vp = f"Transport=1,VlanPort={vlan_port}" if vlan_port else None
            key = _plane_key(router) + ("6" if fam == "6" else "")
            out.setdefault(key, {
                "ip": a.get("address"), "vlan": _int(k.get(vp, "vlanId")) if vp else None,
                "port": k.rdn_value(k.get(vp, "encapsulation"), "EthernetPort") if vp else None, "gw": None})
        default = "0.0.0.0/0" if fam == "4" else "::/0"
        for dn, a in k.of_class("NextHop").items():
            if f"RouteTableIPv{fam}Static=" not in dn or k.get(dn.rsplit(",", 1)[0], "dst") != default:
                continue
            key = _plane_key(k.rdn_value(dn, "Router")) + ("6" if fam == "6" else "")
            if key in out and not out[key]["gw"]:
                out[key]["gw"] = a.get("address")
    return out


def _kget_radio(k, sef_id) -> dict:
    """Radio_HW of a SectorEquipmentFunction: its radio (first RfBranch's RfPort), the radio's RiLink and ports."""
    sef = k.get(f"NodeSupport=1,SectorEquipmentFunction={sef_id}", "rfBranchRef[]") or []
    fru = None
    for ref in sef:
        fru = k.rdn_value(k.get(k.short(ref), "rfPortRef"), "FieldReplaceableUnit")
        if fru:
            break
    if not fru:
        return {}
    out = {"fru": fru, "type": k.get(f"Equipment=1,FieldReplaceableUnit={fru}", "productName")}
    for dn, a in k.of_class("RiLink").items():
        ends = [a.get("riPortRef1"), a.get("riPortRef2")]
        mine = [e for e in ends if k.rdn_value(e, "FieldReplaceableUnit") == fru]
        if not mine:
            continue
        other = next((e for e in ends if e not in mine), None)
        other_fru = k.rdn_value(other, "FieldReplaceableUnit")
        port = k.rdn_value(other, "RiPort")
        if other_fru and not other_fru.upper().startswith("BB"):
            # cascaded behind another radio (B40 on the B41 radio's DATA_2): RiPort_BB names that radio's port
            port = f"{other_fru},{port}"
        out.update({"riLinkId": dn.rsplit("=", 1)[-1], "RiPort_BB": port,
                    "RiPort_Radio": k.rdn_value(mine[0], "RiPort")})
        break
    return out


def _kget_cells(k) -> list[dict]:
    """FDD / TDD cells of the kget with their SectorCarrier (power, antennas) and radio."""
    cells = []
    for cls, kind in (("EUtranCellFDD", "fdd"), ("EUtranCellTDD", "tdd")):
        for dn, a in k.of_class(cls).items():
            name = dn.rsplit("=", 1)[-1]
            refs = a.get("sectorCarrierRef[]") or [a.get("sectorCarrierRef")]
            sc_id = k.rdn_value(next((r for r in refs if r), None), "SectorCarrier")
            sc = k.mos.get(f"ENodeBFunction=1,SectorCarrier={sc_id}", {}) if sc_id else {}
            sef_id = k.rdn_value(sc.get("sectorFunctionRef"), "SectorEquipmentFunction")
            lat, lon = a.get("latitude"), a.get("longitude")
            cells.append({
                "name": name, "kind": kind, "earfcndl": _int(a.get("earfcndl") or a.get("earfcn")),
                "earfcnul": _int(a.get("earfcnul")) if kind == "fdd" else None,
                "bw_dl": _int(a.get("dlChannelBandwidth") or a.get("channelBandwidth")),
                "bw_ul": _int(a.get("ulChannelBandwidth") or a.get("channelBandwidth")),
                "cellId": _int(a.get("cellId")), "group": _int(a.get("physicalLayerCellIdGroup")),
                "sub": _int(a.get("physicalLayerSubCellId")), "tac": _int(a.get("tac")),
                "rach": _int(a.get("rachRootSequence")), "crsGain": _int(a.get("crsGain")),
                "lat": None if str(lat).strip() in ("", "0", "None") else lat,
                "lon": None if str(lon).strip() in ("", "0", "None") else lon,
                "sc": sc_id, "sef": sef_id, "power": _int(sc.get("configuredMaxTxPower")),
                "tx": _int(sc.get("noOfTxAntennas")), "rx": _int(sc.get("noOfRxAntennas")),
                "radio": _kget_radio(k, sef_id) if sef_id else {},
            })
    return cells


def _once(data: SiteData, name: str, build):
    """`build()` once per site: the builders call each other (build_site_basic three times per conversion), and the
    kget part prints its warnings"""
    memo = data.__dict__.setdefault("_mp_vi_memo", {})
    if name not in memo:
        memo[name] = build()
    return memo[name]


def _existing(data: SiteData) -> dict | None:
    return _once(data, "existing", lambda: _existing_node(data))


def _existing_node(data: SiteData) -> dict | None:
    """The running FDD node of a 5G layer addition, from its uploaded kget: the gNB's 'present BB' node, else the
    site's one kget that is not a gNB node. None without a kget (the gNB row then only names it as its anchor)."""
    kgets = getattr(data, "kgets", None) or []
    gnbs = _gnbs(data)
    if not kgets or not gnbs:
        return None
    present = {g["present_bb"] for g in gnbs if g["present_bb"]}
    gnb_nodes = {g["node"] for g in gnbs}
    candidates = [k for k in kgets if k.node not in gnb_nodes]
    k = next((c for c in candidates if c.node in present), None) or (candidates[0] if len(candidates) == 1 else None)
    if k is None:
        return None
    if present and k.node not in present:
        print(f"MP_Vi: kget node {k.node} is not the plan's present BB {sorted(present)} - used as the running node")
    bb = next((dn for dn in k.of_class("FieldReplaceableUnit")
               if re.match(r"Equipment=1,FieldReplaceableUnit=BB", dn)), None)
    transport = _kget_transport(k)
    cp = transport.get("LTECP") or {}
    return {
        "node": k.node, "kget": k.path.name,
        "bb": _bb_type(k.get(bb, "productName")) if bb else None,
        "fru": bb.rsplit("=", 1)[-1] if bb else None,
        # uplink port: the EthernetPort of the LTE_CP VLAN (also the FDD side of the local link to the gNB)
        "tnPortId": cp.get("port") or next((t["port"] for t in transport.values() if t.get("port")), None),
        "enbId": _int(k.get("ENodeBFunction=1", "eNBId")),
        "transport": transport,
        "cells": _kget_cells(k),
    }


def _tdd_key(earfcn) -> str | None:
    try:
        n = int(float(earfcn))
    except (TypeError, ValueError):
        return None
    return next((key for key, (lo, hi) in TDD_EARFCN.items() if lo <= n <= hi), None)


def _site_gnbs(data: SiteData) -> list[dict]:
    return _once(data, "site_gnbs", lambda: _site_gnbs_build(data))


def _site_gnbs_build(data: SiteData) -> list[dict]:
    """_gnbs with the running node's TDD cells moved onto the gNB node (user 2026-12-09: TDD of an FDD+TDD site goes
    to the NR BBU): with no TDD in the plan, the kget's TDD cells become the gNB's (their own values, 'kget');
    otherwise the plan's TDD stays and only borrows the kget TDD cell's TAC (the plan has none)."""
    gnbs = _gnbs(data)
    ex = _existing(data)
    tdd = [c for c in (ex or {}).get("cells", []) if c["kind"] == "tdd"]
    if not tdd or not gnbs:
        return gnbs
    g = next((g for g in gnbs if g["present_bb"] == ex["node"]), gnbs[0])
    if not g["tdd"]:
        sectors = {}
        for c in tdd:
            key, sec = _tdd_key(c["earfcndl"]), _sector(c["name"])
            if not key or not sec:
                print(f"MP_Vi: kget TDD cell {c['name']} (EARFCN {c['earfcndl']}) - no B40 / B41 sector, not moved")
                continue
            t = sectors.setdefault(sec, {"sector": sec, "cells": {}, "group": c["group"], "sub": c["sub"],
                                         "rach": c["rach"], "kget": {}})
            t["cells"][key] = c["name"]
            t["kget"][c["name"]] = c
        g["tdd"] = [sectors[s] for s in sorted(sectors)]
        print(f"MP_Vi: {len(tdd)} TDD cells of {ex['node']} (kget) moved onto {g['node']}")
    else:
        by_tail = {c["name"][-3:].upper(): c for c in tdd}
        for t in g["tdd"]:
            t.setdefault("kget", {})
            for name in t["cells"].values():
                if name and name[-3:].upper() in by_tail:
                    t["kget"][name] = {"tac": by_tail[name[-3:].upper()]["tac"]}
    return gnbs


def _next_address(address):
    """'2400:…:b69a/126' -> '2400:…:b69b/126': the TDD cells on the gNB node take the address after the running FDD
    node's in the same /126 and gateway (kgets NO01IDMP102943 / 108331: GW ::dd, FDD ::de, TDD ::df)."""
    import ipaddress
    if not address:
        return None
    text = str(address).strip()
    addr, _, prefix = text.partition("/")
    try:
        nxt = ipaddress.ip_address(addr) + 1
    except ValueError:
        return None
    return f"{nxt}/{prefix}" if prefix else str(nxt)


# --------------------------------------------------------------------------
# builders
# --------------------------------------------------------------------------

def build_site_basic(data: SiteData) -> list[dict]:
    """One row per node: the new / L1800 4G node, the existing node of an L900 layer addition, the running FDD node of
    a 5G layer addition (with its kget), the 5G gNB."""
    return [dict(r) for r in _once(data, "site_basic", lambda: _build_site_basic(data))]


def _build_site_basic(data: SiteData) -> list[dict]:
    ip = _atom(data)
    rows, seen = [], set()

    for c in _fdd_cells(data):
        if not c["node"] or c["node"] in seen:
            continue
        seen.add(c["node"])
        if c["kind"] == "l900":
            # cells added to the running node (user 2026-12-07): its name, baseband and IPv4 plan
            bb = _l900_bb_type(data)
            rows.append({
                "Site ID": data.key, "eNodeBName": c["node"], "Fingerprint": c["node"],
                "Phy SiteID/Userlabel": c["node"],
                "Configuration_in_Node": CONFIGURATION_IN_NODE,
                **vi_defaults.SITE_BASIC,
                **({"BB_Type": bb} if bb else {}),
                "eNBId": c["enbId"],
                **_l900_transport(data),
                "BSC": _g900_site(data, c["vil"]).get("bsc"),
            })
        else:
            rows.append({
                "Site ID": data.key, "eNodeBName": c["node"], "Fingerprint": c["node"],
                # The VIL site id lives on the ATOM report ('FY27MPC10568'); the RF
                # sheet carries only the NSS id, which is the fallback.
                "Phy SiteID/Userlabel": _get(ip, "site_id") or data.key,
                "Configuration_in_Node": CONFIGURATION_IN_NODE,
                **vi_defaults.SITE_BASIC,
                "eNBId": c["enbId"],
                **_atom_transport(ip),
                "BSC": _g900_site(data, c["vil"]).get("bsc"),
            })

    fdd_nodes = set(seen)       # the RF's own 4G nodes of the site
    ip = _atom(data, "5g")      # the gNB: the 5G layer-addition order (its 4G planes = the FDD node it carries)
    lte = _atom_transport(ip)
    ex = _existing(data)
    if ex and ex["node"] not in seen:
        seen.add(ex["node"])
        rows.append(_existing_site_basic(data, ex, ip, lte))
    for g in _site_gnbs(data):
        if g["node"] in seen:
            continue
        seen.add(g["node"])
        rows.append({
            "Site ID": data.key, "eNodeBName": g["node"], "Fingerprint": g["node"],
            "ENM": g["enm"],
            "Phy SiteID/Userlabel": _get(ip, "site_id") or g["sap"],
            # the gNB node carries TDD LTE cells when the plan lists them (LO01<site>T1n / T2n)
            "Configuration_in_Node": "LTENR" if g["tdd"] else "NR",
            **GNB_SITE_BASIC,
            "eNBId": g["gnb_id"],
            # the 5G order's 4G S1-C / S1-U IPv6 are the running FDD node's (user 2026-12-09: 4G IPs for the existing
            # BBU, not the 5G BBU); TDD cells on the gNB node take the next address of each /126 (same VLAN and
            # gateway), IPv6 only - no IPv4 side on the 5G BBU. No TDD: no LTE_CP / LTE_UP on the gNB node.
            **({"LTE_S1_vlan": lte["LTE_S1_vlan"], "LTE_S1_IP": _next_address(lte["LTE_S1_IP"]),
                "LTE_S1_GW": lte["LTE_S1_GW"], "LTE_UP_vlan": lte["LTE_UP_vlan"],
                "LTE_UP_IP": _next_address(lte["LTE_UP_IP"]), "LTE_UP_GW": lte["LTE_UP_GW"]} if g["tdd"] else {}),
            **_nr_transport(ip),
            **_gnb_fdd_behind(g, lte, fdd_nodes, ex["node"] if ex else None),
        })

    # A site the IP plan knows but no RF sheet does still gets a row,
    # carrying the transport half. Emitting nothing would hide the fact that
    # the sources cover different sites.
    if not rows and ip:
        rows.append({
            "Site ID": data.key,
            "Phy SiteID/Userlabel": _get(ip, "site_id"),
            "Configuration_in_Node": CONFIGURATION_IN_NODE,
            **vi_defaults.SITE_BASIC,
            **_atom_transport(ip),
        })
    return rows


def _existing_site_basic(data: SiteData, ex: dict, ip: dict, lte: dict) -> dict:
    """Site_Basic of the running FDD node (kget): name, baseband, uplink port, eNB id from the kget; OAM / S1-C / S1-U
    = the 5G order's 4G IPv6 (target of its IPv4 -> IPv6 move); IPv4 side (dual stack CP / UP) = the plan's 4G IPv4
    only - no IPv4 plan, no dual stack (the running IPv4 drops behind the gNB node); Abis = the plan's 2G BTS, else
    the kget's."""
    t = ex["transport"]
    row = {
        "Site ID": data.key, "eNodeBName": ex["node"], "Fingerprint": ex["node"],
        # the site's ENM as the 5G plan names it for the gNB (the migration's SNMP / NTP / MME names follow it)
        "ENM": next((g["enm"] for g in _gnbs(data) if g["enm"]), None),
        "Phy SiteID/Userlabel": _get(ip, "site_id") or data.key,
        "Configuration_in_Node": EXISTING_CONFIGURATION,
        **vi_defaults.SITE_BASIC,
        **{k: v for k, v in (("BB_Type", ex["bb"]), ("fieldReplaceableUnitId", ex["fru"]),
                             ("tnPortId", ex["tnPortId"])) if v},
        "eNBId": ex["enbId"],
        **{k: lte[k] for k in ("OAM_vlan", "OAM_IP", "OAM_GW", "LTE_S1_vlan", "LTE_S1_IP", "LTE_S1_GW",
                               "LTE_UP_vlan", "LTE_UP_IP", "LTE_UP_GW")},
    }
    for col, plane in (("LTE_S1", "LTECP"), ("LTE_UP", "LTEUP")):
        run = t.get(plane) or {}
        planned = lte.get(f"{col}_IP_V4"), lte.get(f"{col}_GW_V4")
        row[f"{col}_IP_V4"], row[f"{col}_GW_V4"] = planned
        if planned[0] and run.get("ip") and planned[0].split("/")[0] != str(run["ip"]).split("/")[0]:
            print(f"MP_Vi: {ex['node']} {col} IPv4 - plan {planned[0]}, kget {run['ip']}: the plan's is used")
    abis = t.get("GSMABIS") or {}
    if lte.get("ABIS_IP"):
        row.update({k: lte[k] for k in ("ABIS_vlan", "ABIS_IP", "ABIS_GW")})
        if abis.get("vlan") and str(abis["vlan"]) != str(lte.get("ABIS_vlan")):
            print(f"MP_Vi: {ex['node']} Abis VLAN - plan {lte.get('ABIS_vlan')}, kget {abis['vlan']}")
    elif abis:
        row.update({"ABIS_vlan": abis.get("vlan"), "ABIS_IP": abis.get("ip"), "ABIS_GW": abis.get("gw")})
    if t.get("LTECP6") or t.get("LTEOM6"):
        print(f"MP_Vi: {ex['node']} already has IPv6 on LTE_CP / LTE_OM (kget) - check before running its migration")
    return row


def _gnb_fdd_behind(g: dict, lte: dict, seen: set, running: str | None = None) -> dict:
    # seen: the 4G nodes of this RF
    """The running FDD baseband the plan puts next to the gNB ('present BB', LO02<site>) when it is not a node of this
    RF: EN-DC anchor of the gNB and cascaded behind it on TN_IDL_C, as NO01INMP603547 - its OAM / S1-C / S1-U / Abis
    VLANs (the 5G order's ATOM 4G / 2G planes) bridged LTE_OM / LTE_CP / LTE_UP / GSM_ABIS_Bridge, local X2 / UP link.
    The 5G order's ATOM 4G S1-C / S1-U IPv6 are the FDD node's addresses (its IPv4 -> IPv6 move), with or without TDD
    cells on the gNB (TDD+NR kgets NO01IDMP102943 / 108331 route the local link to them)."""
    # running: the node of the uploaded kget (its own Site_Basic row), else the plan's present BB
    fdd = running or g.get("present_bb")
    if not fdd or fdd in seen:
        return {}
    out = {"Anchor Gnb ID": fdd}
    if seen:
        # the site has a 4G node of its own in this RF (own uplink, the ATOM 4G planes are its): anchor name only
        return out
    # the FDD node's S1-C (X2 end of the local link) / S1-U, IPv6 after its move to IPv6 - also on TDD+NR gNBs
    # (user 2026-12-09: the TDD moved onto the gNB node needs no ENDC address of its own, the FDD still needs the link)
    out.update({"Anchor_ENDC_IP": lte.get("LTE_S1_IP"), "Anchor_ENDC_GW": lte.get("LTE_S1_GW"),
                "Anchor NR IP": lte.get("LTE_UP_IP")})
    bridges = {"Bridge_OAM_vlan": lte.get("OAM_vlan"), "Bridge_CP_vlan": lte.get("LTE_S1_vlan"),
               "Bridge_UP_vlan": lte.get("LTE_UP_vlan"), "Bridge_ABIS_vlan": lte.get("ABIS_vlan")}
    if any(bridges.values()):
        out.update({"Bridge_tnPortId": GNB_BRIDGE_PORT, **{k: v for k, v in bridges.items() if v}})
    return out


def _node_bb(rows: list[dict]) -> dict:
    return {r.get("eNodeBName"): str(r.get("BB_Type") or "") for r in rows}


def build_radio_hw(data: SiteData) -> list[dict]:
    """One radio per FDD sector and layer, per TDD sector and band, per NR sector - see the module docstring."""
    bb = _node_bb(build_site_basic(data))
    rows, seen = [], set()
    for c in _fdd_cells(data):
        layer = _layer_of(c["earfcndl"], c["name"])
        radio = _fdd_radio(layer, _sector(c["name"]), bb.get(c["node"]))
        if radio is None:
            if layer:
                print(f"MP_Vi: {c['name']} - no {layer} radio port in the standard for this sector, no Radio_HW row")
            continue
        unit, port = radio
        if (c["node"], unit) in seen:
            continue
        seen.add((c["node"], unit))
        rows.append({
            "eNodeBName": c["node"], "Configuration_in_Node": CONFIGURATION_IN_NODE,
            "sectorEquipmentFunctionId": f"S{unit}", "Tech": "LTE",
            "Baseband_Type": bb.get(c["node"]), "Radio_Type": FDD_RADIO[layer]["Radio_Type"],
            "Radio_UnitId": unit, "riLinkId": unit, "RiPort_BB": port, "RiPort_Radio": "DATA_1",
        })
    ex = _existing(data)
    for c in (ex or {}).get("cells", []):
        # the running node's FDD radios as they are on air (kget); its TDD radios go with the cells to the gNB node
        r = c["radio"]
        if c["kind"] != "fdd" or not r or not c["sef"] or (ex["node"], c["sef"]) in seen:
            continue
        seen.add((ex["node"], c["sef"]))
        rows.append({
            "eNodeBName": ex["node"], "Configuration_in_Node": EXISTING_CONFIGURATION,
            "sectorEquipmentFunctionId": c["sef"], "Tech": "LTE",
            "Baseband_Type": bb.get(ex["node"]), "Radio_Type": r.get("type"),
            "Radio_UnitId": re.sub(r"^RRU-", "", r["fru"]), "riLinkId": r.get("riLinkId"),
            "RiPort_BB": r.get("RiPort_BB"), "RiPort_Radio": r.get("RiPort_Radio"),
        })
    for g in _site_gnbs(data):
        radios = _tdd_radios(g["tdd"])
        # the B41 radio first: the B40 radio's RiLink goes through it
        for key in ("t2500", "t2300"):
            for t in g["tdd"]:
                if (key, t["sector"]) not in radios:
                    continue
                unit, port = radios[(key, t["sector"])]
                rows.append({
                    "eNodeBName": g["node"], "Configuration_in_Node": "LTENR",
                    "sectorEquipmentFunctionId": f"S{unit}", "Tech": "LTE",
                    "Baseband_Type": bb.get(g["node"]), "Radio_Type": TDD_LAYER[key]["Radio_Type"],
                    "Radio_UnitId": unit, "riLinkId": unit, "RiPort_BB": port, "RiPort_Radio": "DATA_1",
                })
        for n in g["nr"]:
            if not n["local"] or n["sector"] > len(NR_PORTS):
                continue
            sef = f"S{n['local']}_N78"
            rows.append({
                "eNodeBName": g["node"], "Configuration_in_Node": "LTENR" if g["tdd"] else "NR",
                "sectorEquipmentFunctionId": sef, "Tech": "NR",
                "Baseband_Type": bb.get(g["node"]), "Radio_Type": NR_DEFAULTS["Radio_Type"],
                "Radio_UnitId": f"AAS-{sef}", "riLinkId": sef, "RiPort_BB": NR_PORTS[n["sector"] - 1],
                "RiPort_Radio": "DATA_1",
            })
    return rows


def build_lte_cell(data: SiteData) -> list[dict]:
    """The site's FDD cells (new / L1800 / L900 layer addition) and the gNB's TDD cells."""
    bb = _node_bb(build_site_basic(data))
    rows = []
    for c in _fdd_cells(data):
        layer = _layer_of(c["earfcndl"], c["name"])
        radio = _fdd_radio(layer, _sector(c["name"]), bb.get(c["node"]))
        # 'Bucket' names the carrier where the plan has it (MAG); this sheet
        # does not, so the cell-name rule stands in.
        cell_type = c["cell_type"] or "FDD"
        g9 = _g900_site(data, c["vil"])
        # the new G900 cell of the sector rides on the L900 radio (mixed mode, LTE tool MP_Vi GSM part)
        gsm = g9.get("cells", {}).get(str(_sector(c["name"]))) if layer == "L900" else None
        rows.append({
            "eNodeBName": c["node"],
            "eUtranCellFDDId": c["name"],
            "Eutrancell_Type": cell_type,
            "Configuration_in_Node": CONFIGURATION_IN_NODE,
            "Script_Required": SCRIPT_REQUIRED,
            # the sector's radio (Radio_HW): S1-S3 for F21-F23, S13-S15 for F11-F13; SectorCarrier the same number
            "sectorEquipmentFunctionId": f"S{radio[0]}" if radio else None,
            "sectorCarrierId": radio[0] if radio else None,
            "enbId": c["enbId"],
            "earfcndl": c["earfcndl"],
            "earfcnul": c["earfcnul"],
            "dlChannelBandwidth": c["bw"],
            "ulChannelBandwidth": c["bw"],
            "cellId": c["cellId"],
            "physicalLayerCellIdGroup": c["group"],
            "physicalLayerSubCellId": c["sub"],
            "tac": c["tac"],
            "rachRootSequence": c["rach"],
            # Fixed for the circle, so applied first: the plan's power / CRS gain win over them.
            **vi_defaults.cell_overrides(c["name"], cell_type),
            **({"configuredMaxTxPower": c["power"]} if c["power"] else
               ({"configuredMaxTxPower": FDD_RADIO[layer]["power"]} if layer in FDD_RADIO else {})),
            **({"crsGain": c["crsGain"]} if c["crsGain"] else {}),
            "Latitude": g9.get("lat"), "Longitude": g9.get("lon"),
            "GSM_Sector_Name": gsm,
            # LTE-CELL No Of TRX (user 2026-12-09): G900_DT TRX of the sector - G900 only, MP_Vi plans no G1800
            "No Of TRX": (f"G900-{g9['trx'][str(_sector(c['name']))]}" if gsm and g9.get("trx", {}).get(str(_sector(c["name"])))
                          else None),
        })
    ex = _existing(data)
    for c in (ex or {}).get("cells", []):
        if c["kind"] != "fdd":
            continue
        # the running node's FDD cells as on air (kget) - already there, no cell scripts (Script_Required NO)
        rows.append({
            "eNodeBName": ex["node"], "eUtranCellFDDId": c["name"], "Eutrancell_Type": "FDD",
            "Configuration_in_Node": EXISTING_CONFIGURATION, "Script_Required": "NO",
            "sectorEquipmentFunctionId": c["sef"], "sectorCarrierId": c["sc"], "enbId": ex["enbId"],
            "earfcndl": c["earfcndl"], "earfcnul": c["earfcnul"],
            "dlChannelBandwidth": c["bw_dl"], "ulChannelBandwidth": c["bw_ul"],
            "cellId": c["cellId"], "physicalLayerCellIdGroup": c["group"], "physicalLayerSubCellId": c["sub"],
            "tac": c["tac"], "rachRootSequence": c["rach"],
            **vi_defaults.cell_overrides(c["name"], "FDD"),
            **{k: v for k, v in (("configuredMaxTxPower", c["power"]), ("noOfTxAntennas", c["tx"]),
                                 ("noOfRxAntennas", c["rx"]), ("crsGain", c["crsGain"])) if v},
            "Latitude": c["lat"], "Longitude": c["lon"],
        })
    for g in _site_gnbs(data):
        radios = _tdd_radios(g["tdd"])
        g9 = _g900_site(data, g["vil"])
        for t in g["tdd"]:
            for key, layer in TDD_LAYER.items():
                name = t["cells"].get(key)
                if not name:
                    continue
                radio = radios.get((key, t["sector"]))
                rows.append({
                    "eNodeBName": g["node"],
                    "eUtranCellFDDId": name,
                    "Eutrancell_Type": "TDD",
                    "Configuration_in_Node": "LTENR",
                    "Script_Required": SCRIPT_REQUIRED,
                    "sectorEquipmentFunctionId": f"S{radio[0]}" if radio else None,
                    "sectorCarrierId": radio[0] if radio else None,
                    # the gNB node's eNB id is its gNB id (NO01IDMP108331 / 102943)
                    "enbId": g["gnb_id"],
                    "earfcndl": layer["earfcndl"],
                    "dlChannelBandwidth": layer["bw"],
                    "ulChannelBandwidth": layer["bw"],
                    "cellId": str(layer["cell_base"] + t["sector"]),
                    "physicalLayerCellIdGroup": t["group"],
                    "physicalLayerSubCellId": t["sub"],
                    "rachRootSequence": t["rach"],
                    **vi_defaults.cell_overrides(name, "TDD"),
                    **TDD_CELL,
                    "Latitude": g9.get("lat"), "Longitude": g9.get("lon"),
                    **_kget_tdd_values(t.get("kget", {}).get(name)),
                })
    return rows


def _kget_tdd_values(c: dict | None) -> dict:
    """LTE-CELL values of a TDD cell from the running node's kget (moved onto the gNB node): every value it has."""
    if not c:
        return {}
    cols = {"earfcndl": "earfcndl", "bw_dl": "dlChannelBandwidth", "bw_ul": "ulChannelBandwidth", "cellId": "cellId",
            "group": "physicalLayerCellIdGroup", "sub": "physicalLayerSubCellId", "tac": "tac",
            "rach": "rachRootSequence", "power": "configuredMaxTxPower", "tx": "noOfTxAntennas",
            "rx": "noOfRxAntennas", "crsGain": "crsGain", "lat": "Latitude", "lon": "Longitude"}
    return {col: c[key] for key, col in cols.items() if c.get(key) not in (None, "")}


def build_nr_cell(data: SiteData) -> list[dict]:
    """One row per planned NR sector (Sec 1 / 2 / 3): cell name ('5G Cell id'), local cell id ('5G Cell id Numeric',
    also the NRSectorCarrier), PCI = 3 x PhysicalLayerCellIdGroup + PhysicalLayerSubCellId, RACH root sequence ('5G'
    block), the rest as on the Vi MP gNB kgets (NR_DEFAULTS)."""
    rows = []
    for g in _gnbs(data):
        g9 = _g900_site(data, g["vil"])
        for n in g["nr"]:
            rows.append({
                "gNodeBName": g["node"],
                "gUtranCell": n["cell"],
                "gNBId": g["gnb_id"],
                "sectorEquipmentFunctionId": "S%s_N78" % n["local"] if n["local"] else None,
                "nRSectorCarrierId": n["local"],
                "cellLocalId": n["local"],
                "nRPCI": n["pci"],
                "rachRootSequence": n["rach"],
                **NR_DEFAULTS,
                "Latitude": g9.get("lat"), "Longitude": g9.get("lon"),
            })
    return rows


BUILDERS = {
    "Site_Basic": build_site_basic,
    "Radio_HW": build_radio_hw,
    "LTE-CELL": build_lte_cell,
    "NR-CELL": build_nr_cell,
}
