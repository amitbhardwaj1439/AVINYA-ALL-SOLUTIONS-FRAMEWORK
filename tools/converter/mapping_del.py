"""DEL circle: input columns -> template columns.

DEL supplies Ericsson SSIS exports like AP, but laid out the other way round.
AP's sheets are **wide**: one row per site, with the cell/radio block repeated
across the columns. DEL's are **tall**: one row per cell and one row per radio,
with the node named in column 0 of every row. So none of AP's block machinery is
needed here - a row *is* a record - and the rules read columns by occurrence
instead, which matters because these sheets do repeat a name within one row
(`fieldReplaceableUnitId` is the radio first and the baseband second).

The other structural difference is that **a DEL site carries two 4G nodes**:
'LD47793' holds the L900, L1800 and TDD layers, 'LU47793' the L2100 one, and
they are separate managed elements with their own eNBId, cells and radios. Every
sheet therefore has to be grouped by its own row's node name rather than given a
site-level one, because the generator joins Site_Basic, Radio_HW and LTE-CELL on
`eNodeBName`.

The 2G node is spelled 'X47793' and lives in its own SSIS, which supplies the
ABIS transport.
"""
from __future__ import annotations

import re

from .mapping_ap import band_label, ri_port, strip_dot, unit_id
from .sitedata import SheetHit, SiteData

CIRCLE = "DEL"

# 'LD47793', 'LU47793' and 'X47793' are three nodes of site 47793; the id is the
# bare number. The AP rule ('L' + site id) never fires on these and would be
# wrong if it did, so it stays on only to leave AP-shaped names alone.
STRIP_NODE_PREFIX = True
NUMERIC_SITE_IDS = True

# Sheets are found by the columns they carry, not by name: the numbers in
# 'S_FDD_22RN' / 'S_TDD_44RN' / 'S_SiteBasic_IPv6' spell the configuration and
# the IP version of one particular delivery, and a substring that matched them
# would miss the next SSIS. The anchor column is the sheet's subject and does
# not move.
FDD_CELL_ANCHOR = "eUtranCellFDDId"
TDD_CELL_ANCHOR = "eUtranCellTDDId"
RADIO_ANCHOR = "riLinkId"
NODE_ANCHOR = "eNBId"           # S_SiteBasic_IPv4 / _IPv6
GSM_ANCHOR = "gsmSectorId"      # S_2G_RN

# Written as a fixed value rather than read from the inputs, as in AP.
CONFIGURATION_IN_NODE = "LTE"
SCRIPT_REQUIRED = "YES"

# LTE-CELL's MME column is a vendor selector, not an MME id - see
# mapping_ap.MME_VENDOR. Nothing in the DEL inputs names a vendor either.
MME_VENDOR = "CISCO"

# LTE-CELL crsGain; no DEL input sheet has the column. DEL kgets: L2100 (F1), L1800 (F3), L900 (F8) and TDD T1 cells
# are 0 (single tuned cells aside); TDD T2 is not fixed (0 or 300) and keeps the user's 300 (2026-12-09).
CRS_GAIN = 300
CRS_GAIN_BY_BAND = {"_F1_": 0, "_F3_": 0, "_F8_": 0, "_T1_": 0}


def crs_gain(cell):
    """crsGain of a DEL cell by the band token of its name"""
    return next((g for band, g in CRS_GAIN_BY_BAND.items() if band in str(cell or "")), CRS_GAIN)

# DEL standard radios (user 2026-12-09, Radio_HW of site 46772): Radio_UnitId -> (Radio_Type, baseband RiPort).
# The SSIS names radios only by position ('RRU-31') and numbers its riPortId A, B, C ... in row order, which is not
# how DEL cables them: L900 31-34 on F/G/H/J, L1800 7-10 on A-D, L2100 51-54 on L/M/N/P, TDD 13-16 on A-D.
RADIO_STANDARD = {
    **{u: ("2219 B0A", p) for u, p in zip((31, 32, 33, 34), "FGHJ")},
    **{u: ("2219 B3", p) for u, p in zip((7, 8, 9, 10), "ABCD")},
    **{u: ("2219 B1", p) for u, p in zip((51, 52, 53, 54), "LMNP")},
    **{u: ("4412 B40", p) for u, p in zip((13, 14, 15, 16), "ABCD")},
}
# 2G SSIS Trx frequencyBand -> the band name of LTE-CELL No Of TRX
GSM_BAND_NAMES = {"8": "G900", "3": "G1800"}

UNMAPPED = {
    "Site_Basic": {
        "ENM": "no ENM name in the DEL SSIS",
        # LTE_Integration_Scripting_Automtion picks DEL's SiteBasic and
        # SiteEquipment scripts by the BBU model in this column ('6630',
        # '6651', '5216', ...), so a blank here means no commissioning script
        # is written for the node.
        "BB_Type": "the DEL SSIS never names the baseband model: Node Type is "
                   "'Baseband', #Template is the folder path 'DL\\4G_SiteBasic_IPv6' "
                   "and S_Base_HW carries no columns at all. Only the file name "
                   "hints at the hardware - fill this in before generating scripts",
        "tnPortId": "no transport-port reference in the DEL SSIS: nothing names a "
                    "TN_ interface, and there is no upIpAddressRef column as in AP",
        "Bridge_tnPortId": "not present in any DEL sheet",
        "NR_PORT": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "NR_vlan": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "NR_IP": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "NR_GW": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "NR_ENDC_IP": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "NR_ENDC_GW": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "Anchor_ENDC_IP": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "Anchor_ENDC_GW": "no 5G IP plan in the inputs (5G mail: gNB IP1 / IP2, 5G VLAN / GW, Anchor eNB IP1)",
        "Anchor Gnb ID": "no 5G data in the DEL inputs",
        "Anchor NR IP": "no 5G data in the DEL inputs",
    },
    "Radio_HW": {
        # Same consequence as BB_Type: the RRU_* script templates are chosen by
        # the model number in this column (RADIO_STANDARD fills the DEL standard units).
        "Radio_Type": "the DEL SSIS names radios by position ('RRU-31'), never by "
                      "model; filled for the DEL standard units (RADIO_STANDARD: 31-34, "
                      "7-10, 51-54, 13-16) - fill any other unit in before generating scripts",
        "Baseband_Type": "no baseband model anywhere in the DEL inputs; the "
                         "equipment sheets give the baseband only its FRU number ('4')",
    },
    "LTE-CELL": {
        "No Of TRX": "no Trx on the 2G SSIS for the cell's GSM sector, or not the L900 cell of a "
                     "GSM sector",
    },
    "NR-CELL": {
        "*": "no 5G mail sheet in the inputs: save the 5G mail table (Site Id, nRCellCUId, Cell, nrPCI, "
             "nrRSI/RACH, Gnodeb, RIM ID) as an Excel and upload it with the SSIS",
    },
}

# NR-CELL: what the 5G mail gives per cell (Site Id, nRCellCUId, Cell, nrPCI, nrRSI/RACH, Gnodeb, RIM ID) and the rest
# as on every DEL 4G+5G kget (DL-NL49053-1, DL-NL1514-1, DL-NL18179-1, 2026-12-10): the gNB is the node of the site's
# TDD cells, sector N (A=1, B=2, C=3) on SectorEquipmentFunction SN_N1 / NRSectorCarrier SN_N11, cellLocalId 31N,
# SSB 629952, arfcnDL/UL 630000, 100 MHz, 200 W, nRTAC = the node's LTE tac, lat / long = its LTE cells'.
NR_MAIL_COLUMNS = {                 # template column -> mail headers (compared without case / spaces / punctuation)
    "gUtranCell": ("nRCellCUId", "nRCellDUId", "gUtranCell", "NR Cell Name"),
    "Cell": ("Cell", "Sector"),
    "nRPCI": ("nrPCI", "nRPCI", "PCI"),
    "rachRootSequence": ("nrRSI/RACH", "nrRSI", "RSI", "RACH", "rachRootSequence"),
    "gNBId": ("Gnodeb", "gNodeB", "gNBId", "gNodeB ID", "Gnodeb ID"),
    "SetID": ("RIM ID", "RIMID", "SetID", "Set ID"),
}
NR_RADIO_TYPE = "AIR 3268 B78AA"    # DL-NL18179-1; not in the mail (DL-NL49053-1 AIR 3268 B42, DL-NL1514-1 AIR 3255)
NR_FIXED = {"ssbFrequency": 629952, "arfcnDL": 630000, "arfcnUL": 630000, "bSChannelBwDL/UL": 100,
            "configuredMaxTxPower": 200000}


# -- reading a tall sheet ----------------------------------------------------

class Record:
    """One row of a sheet, read by column name and occurrence.

    `Block` cannot serve here: it keys its window by column name, so where a
    name repeats within the row it keeps only the last one - and on the DEL
    equipment sheets `fieldReplaceableUnitId` is the radio ('RRU-31') at its
    first occurrence and the baseband ('4') at its second.
    """

    def __init__(self, hit: SheetHit, row: list):
        self.hit = hit
        self.row = row

    def get(self, column_name: str, occurrence: int = 0) -> str | None:
        cols = self.hit.sheet.occurrences(column_name)
        if occurrence >= len(cols):
            return None
        index = cols[occurrence].index
        return self.row[index] if index < len(self.row) else None

    def by_mo(self, mo_pattern: str) -> str | None:
        """The value of the first column whose MO path matches.

        The transport columns are all called 'address' or 'vlanId' and are told
        apart only by the MO they write to - Router(1) vs Router(2), the
        interface address vs the route's next hop.
        """
        rx = re.compile(mo_pattern, re.IGNORECASE)
        for col in self.hit.sheet.columns:
            if col.mo and rx.search(col.mo) and col.index < len(self.row):
                if self.row[col.index] is not None:
                    return self.row[col.index]
        return None

    @property
    def node(self) -> str | None:
        """The node this row belongs to - column 0 on every DEL sheet."""
        return self.get("Name")


def records(data: SiteData, anchor: str) -> list[Record]:
    """Every row of every sheet carrying `anchor`, as records."""
    out = []
    for hit in data.sheets_with(anchor):
        for row in hit.rows:
            record = Record(hit, row)
            if record.get(anchor) is not None:
                out.append(record)
    return out


def _router(record: Record, router: int) -> dict:
    """The IP / gateway / VLAN of one router, selected on MO path.

    Router(1)/(2)/(3) are positional in the SSIS and map to OAM / LTE_S1 /
    LTE_UP, as in AP. Both IP versions are accepted: DEL delivers OAM over IPv6
    (`Router(1) InterfaceIPv6(1) AddressIPv6(1)`) while S1 and UP stay IPv4, and
    the same workbook ships an all-IPv4 sheet for the sites that use it.
    """
    return {
        "ip": record.by_mo(rf"Router\({router}\).*InterfaceIPv[46]\(1\)"
                           rf".*AddressIPv[46]\(1\).*address"),
        "gw": record.by_mo(rf"Router\({router}\).*RouteTableIPv[46]Static\(1\)"
                           rf".*NextHop\(1\).*address"),
        "vlan": record.by_mo(rf"VlanPort\({router}\).*vlanId"),
    }


# -- Site_Basic --------------------------------------------------------------

def _baseband_units(data: SiteData) -> dict[str, str]:
    """node -> the FRU number of its baseband.

    The equipment sheets state two FRUs per radio row: the radio at the first
    `fieldReplaceableUnitId` and, at the second, the baseband it hangs off - the
    same unit the RiLink's `riPortRef1` points at ('FieldReplaceableUnit=4').
    """
    out: dict[str, str] = {}
    for record in records(data, RADIO_ANCHOR):
        node, unit = record.node, record.get("fieldReplaceableUnitId", 1)
        if node and unit:
            out.setdefault(node, unit)
    return out


def _abis(data: SiteData) -> dict | None:
    """The GSM node's transport, from the 2G SSIS.

    Recognised as the transport sheet that has no eNBId: the 2G delta sheet
    carries the same 'address' and 'vlanId' columns under the same Router(1) /
    VlanPort(1) MO paths as the 4G SiteBasic sheets, and nothing but the
    absence of the eNB tells them apart.
    """
    for hit in data.sheets_with("vlanId"):
        if hit.sheet.has(NODE_ANCHOR):
            continue
        for row in hit.rows:
            return _router(Record(hit, row), 1)
    return None


def abis_node(data: SiteData, nodes: list[str]) -> str | None:
    """Which 4G node the GSM ABIS transport belongs to.

    A DEL site runs two 4G nodes, and the 2G SSIS names neither: its ABIS row is
    keyed on the GSM node ('X47793'). But its TRXs say which sectors they sit
    on - `sectorEquipmentFunctionRef = ...SectorEquipmentFunction=S31` - and
    those sector equipment functions are declared by exactly one of the 4G
    nodes' equipment sheets. So GSM shares that node's radios, and the ABIS
    addressing belongs on its row.
    """
    wanted = set()
    for record in records(data, GSM_ANCHOR):
        for col in record.hit.sheet.occurrences("sectorEquipmentFunctionRef"):
            if col.index >= len(record.row):
                continue
            m = re.search(r"SectorEquipmentFunction=([A-Za-z0-9_]+)",
                          str(record.row[col.index] or ""))
            if m:
                wanted.add(m.group(1))
    if not wanted:
        return None

    for record in records(data, RADIO_ANCHOR):
        if record.get("sectorEquipmentFunctionId") in wanted and record.node in nodes:
            return record.node
    return None


def gsm_sectors(data: SiteData) -> tuple[dict[str, str], str | None]:
    """({sectorEquipmentFunctionId: gsmSectorName}, BSC broker) from the 2G SSIS (S_2G_RN): each GsmSector row names
    its sector ('X47288A'), the BSC end broker and, on its first Trx, the SEF it sits on ('S31') - the 4G cells on
    that SEF carry the name (LTE-CELL GSM_Sector_Name, user 2026-12-09)"""
    names, broker = {}, None
    for record in records(data, "gsmSectorName"):
        broker = broker or record.get("bscBrokerIpAddress")
        sef = sector_equipment_id(record.get("sectorEquipmentFunctionRef"))
        if sef and record.get("gsmSectorName"):
            names.setdefault(sef, str(record.get("gsmSectorName")).strip())
    return names, broker


def gsm_trx_counts(data: SiteData) -> dict[str, str]:
    """{sectorEquipmentFunctionId of the GSM sector's L900 Trx: 'G900-4,G1800-4'} from the 2G SSIS (S_2G_RN): each
    GsmSector row lists its Trx (trxId, frequencyBand 8 / 3, sectorEquipmentFunctionRef) - counted per band for the
    LTE-CELL No Of TRX of the L900 cell on that SEF (user 2026-12-09)"""
    out = {}
    for record in records(data, "gsmSectorName"):
        counts, l900_sef = {}, None
        for n in range(len(record.hit.sheet.occurrences("trxId"))):
            if not record.get("trxId", n):
                continue
            band = GSM_BAND_NAMES.get(str(record.get("frequencyBand", n) or "").strip().split(".")[0])
            if not band:
                continue
            counts[band] = counts.get(band, 0) + 1
            if band == "G900":
                l900_sef = l900_sef or sector_equipment_id(record.get("sectorEquipmentFunctionRef", n))
        if counts and l900_sef:
            out.setdefault(l900_sef, ",".join(f"{b}-{c}" for b, c in counts.items()))
    return out


def build_site_basic(data: SiteData) -> list[dict]:
    """One row per node - a DEL site has two 4G nodes, not one."""
    basebands = _baseband_units(data)

    rows, nodes = [], []
    for record in records(data, NODE_ANCHOR):
        node = record.node
        if node in nodes:               # the IPv4 and IPv6 sheets overlap
            continue
        nodes.append(node)
        oam, s1, up = _router(record, 1), _router(record, 2), _router(record, 3)
        rows.append({
            "Site ID": data.key,
            "eNodeBName": node,
            "Fingerprint": record.get("fingerprint"),
            "Phy SiteID/Userlabel": record.get("userLabel"),
            "Configuration_in_Node": CONFIGURATION_IN_NODE,
            "eNBId": record.get("eNBId"),
            "fieldReplaceableUnitId": basebands.get(node),
            "OAM_vlan": oam["vlan"], "OAM_IP": oam["ip"], "OAM_GW": oam["gw"],
            "LTE_S1_vlan": s1["vlan"], "LTE_S1_IP": s1["ip"], "LTE_S1_GW": s1["gw"],
            "LTE_UP_vlan": up["vlan"], "LTE_UP_IP": up["ip"], "LTE_UP_GW": up["gw"],
        })

    # ABIS comes from the 2G SSIS and belongs to one node, not to both.
    abis = _abis(data)
    if abis and rows:
        owner = abis_node(data, nodes) or nodes[0]
        for row in rows:
            if row["eNodeBName"] == owner:
                row.update({"ABIS_vlan": abis["vlan"], "ABIS_IP": abis["ip"],
                            "ABIS_GW": abis["gw"], "Broker_IP": gsm_sectors(data)[1]})
    return rows


# -- Radio_HW ----------------------------------------------------------------

def sector_bands(data: SiteData) -> dict[tuple[str | None, str | None], str]:
    """(node, sectorEquipmentFunctionId) -> band label.

    The equipment sheets never state a radio's band; the cells carried on it do,
    through their EARFCN, and every cell names its sector equipment function
    outright in `sectorFunctionRef`. Keyed by node as well as by sector because
    the two nodes number their sectors independently.
    """
    out: dict[tuple[str | None, str | None], str] = {}
    for anchor, earfcn_columns in ((FDD_CELL_ANCHOR, ("earfcndl",)),
                                   (TDD_CELL_ANCHOR, ("earfcn",))):
        for record in records(data, anchor):
            sector = sector_equipment_id(record.get("sectorFunctionRef"))
            band = band_label(next((record.get(c) for c in earfcn_columns
                                    if record.get(c)), None))
            if sector and band:
                out.setdefault((record.node, sector), band)
    return out


def sector_equipment_id(ref: str | None) -> str | None:
    """'NodeSupport=1,SectorEquipmentFunction=S31' -> 'S31'."""
    if not ref:
        return None
    m = re.search(r"SectorEquipmentFunction=([A-Za-z0-9_]+)", ref)
    return m.group(1) if m else None


def build_radio_hw(data: SiteData) -> list[dict]:
    """One row per radio, from the FDD and TDD equipment sheets."""
    bands = sector_bands(data)
    rows, seen = [], set()

    for record in records(data, RADIO_ANCHOR):
        node = record.node
        sector = record.get("sectorEquipmentFunctionId")
        # One row per RiLink of a node. The FDD and TDD sheets never describe
        # the same radio, but a re-delivered SSIS can repeat one.
        key = (node, record.get(RADIO_ANCHOR))
        if key in seen:
            continue
        seen.add(key)
        rows.append(_standard_radio({
            "eNodeBName": node,
            "Configuration_in_Node": CONFIGURATION_IN_NODE,
            "sectorEquipmentFunctionId": sector,
            "Tech": bands.get((node, sector)),
            # The radio is the first fieldReplaceableUnitId ('RRU-31'); the
            # second is the baseband it hangs off ('4').
            "Radio_UnitId": unit_id(record.get("fieldReplaceableUnitId", 0)),
            "riLinkId": record.get(RADIO_ANCHOR),
            # riPortId is the baseband end of the link, stated under
            # FieldReplaceableUnit(2)/RiPort(1), and repeated in riPortRef1.
            "RiPort_BB": record.get("riPortId") or ri_port(record.get("riPortRef1")),
            "RiPort_Radio": ri_port(record.get("riPortRef2")),
        }))

    # A sector with cells but no equipment row: the SSIS's TDD equipment sheet (S_TDD_44HW) is often left empty while
    # S_TDD_44RN has the cells on SEF S13-S16. One radio per such SEF, unit / RiLink = the SEF number (DEL standard).
    have = {(r["eNodeBName"], r["sectorEquipmentFunctionId"]) for r in rows}
    for (node, sector), band in bands.items():
        unit = re.sub(r"\D", "", sector or "")
        if (node, sector) in have or not unit:
            continue
        have.add((node, sector))
        rows.append(_standard_radio({
            "eNodeBName": node, "Configuration_in_Node": CONFIGURATION_IN_NODE, "sectorEquipmentFunctionId": sector,
            "Tech": band, "Radio_UnitId": unit, "riLinkId": unit, "RiPort_BB": None, "RiPort_Radio": "DATA_1",
        }))
    return rows


def _standard_radio(row: dict) -> dict:
    """Radio_Type and baseband RiPort of a DEL standard unit (RADIO_STANDARD), by Radio_UnitId"""
    try:
        standard = RADIO_STANDARD.get(int(str(row.get("Radio_UnitId")).strip()))
    except ValueError:
        standard = None
    if standard:
        row["Radio_Type"], row["RiPort_BB"] = standard
    return row


def _warn_shared_ports(rows: list[dict]) -> None:
    """Two radios of one node on the same baseband RiPort (RADIO_STANDARD gives L1800 and TDD both A-D, which fits only
    when TDD is on its own node) - said, not changed: the RF owner decides"""
    seen = {}
    for r in rows:
        key = (r["eNodeBName"], r.get("RiPort_BB"))
        if r.get("RiPort_BB") and key in seen:
            print(f"  WARN  Radio_HW {r['eNodeBName']}: RiPort {r['RiPort_BB']} on radio {seen[key]} and radio "
                  f"{r['Radio_UnitId']} - check the RiPort_BB before generating scripts")
        seen.setdefault(key, r.get("Radio_UnitId"))


# -- LTE-CELL ----------------------------------------------------------------

def _enb_ids(data: SiteData) -> dict[str, str]:
    """node -> eNBId, from the SiteBasic sheet.

    The DEL cell sheets do not carry eNBId at all, and the site's two nodes have
    different ones (947793 and 647793), so it is looked up per node.
    """
    out: dict[str, str] = {}
    for record in records(data, NODE_ANCHOR):
        if record.node:
            out.setdefault(record.node, record.get("eNBId"))
    return out


def build_lte_cell(data: SiteData) -> list[dict]:
    """One row per LTE cell, FDD and TDD."""
    enbs = _enb_ids(data)
    rows = []
    # the GSM sectors share the radios (SEFs) of the node that owns the ABIS
    gsm, _ = gsm_sectors(data)
    trx = gsm_trx_counts(data)
    owner = abis_node(data, list(enbs)) if gsm else None

    for anchor, kind in ((FDD_CELL_ANCHOR, "FDD"), (TDD_CELL_ANCHOR, "TDD")):
        for record in records(data, anchor):
            # The TDD sheet carries a single 'earfcn' and 'channelBandwidth'
            # where FDD splits them into dl/ul.
            earfcn_dl = record.get("earfcndl") or record.get("earfcn")
            bandwidth = record.get("channelBandwidth")
            rows.append({
                "eNodeBName": record.node,
                "eUtranCellFDDId": record.get(anchor),
                "Eutrancell_Type": kind,
                "Configuration_in_Node": CONFIGURATION_IN_NODE,
                "Script_Required": SCRIPT_REQUIRED,
                "MME": MME_VENDOR,
                "sectorEquipmentFunctionId": sector_equipment_id(
                    record.get("sectorFunctionRef")),
                "sectorCarrierId": record.get("sectorCarrierId"),
                "enbId": enbs.get(record.node),
                "earfcndl": earfcn_dl,
                "earfcnul": record.get("earfcnul"),
                "dlChannelBandwidth": record.get("dlChannelBandwidth") or bandwidth,
                "ulChannelBandwidth": record.get("ulChannelBandwidth") or bandwidth,
                # Already written without the decimal point in these sheets
                # ('28418236' = 28.418236); strip_dot leaves them alone.
                "Latitude": strip_dot(record.get("latitude")),
                "Longitude": strip_dot(record.get("longitude")),
                "cellId": record.get("cellId"),
                "physicalLayerCellIdGroup": record.get("physicalLayerCellIdGroup"),
                "physicalLayerSubCellId": record.get("physicalLayerSubCellId"),
                "tac": record.get("tac"),
                "rachRootSequence": record.get("rachRootSequence"),
                "configuredMaxTxPower": record.get("configuredMaxTxPower"),
                "noOfTxAntennas": record.get("noOfTxAntennas"),
                "noOfRxAntennas": record.get("noOfRxAntennas"),
                "crsGain": crs_gain(record.get(anchor)),
                "GSM_Sector_Name": gsm.get(sector_equipment_id(record.get("sectorFunctionRef")))
                                   if record.node == owner else None,
                # the GSM sector's Trx per band, on its L900 cell (the SEF its G900 Trx use)
                "No Of TRX": trx.get(sector_equipment_id(record.get("sectorFunctionRef")))
                             if record.node == owner else None,
            })
    return rows


# -- NR-CELL -----------------------------------------------------------------

def _norm(name) -> str:
    return re.sub(r"[^a-z0-9]", "", str(name or "").lower())


def _mail_value(record: Record, column: str):
    """A 5G mail value by template column (NR_MAIL_COLUMNS), whatever spelling the mail header has"""
    wanted = {_norm(n) for n in NR_MAIL_COLUMNS[column]}
    for col in record.hit.sheet.columns:
        if _norm(col.name) in wanted and col.index < len(record.row) and record.row[col.index] is not None:
            return record.row[col.index]
    return None


def _sector_number(cell_name, letter) -> int | None:
    """A -> 1, B -> 2, C -> 3 ... from the mail's Cell column, else the last letter of the cell name"""
    for v in (letter, str(cell_name or "").strip()[-1:]):
        v = str(v or "").strip().upper()
        if len(v) == 1 and v.isalpha():
            return ord(v) - ord("A") + 1
    return None


def _mail_records(data: SiteData) -> list[Record]:
    """Rows of the 5G mail sheet: a sheet with an NR cell name and a PCI column (header spellings vary per mail)"""
    cell_names, pci_names = ({_norm(n) for n in NR_MAIL_COLUMNS[c]} for c in ("gUtranCell", "nRPCI"))
    mail = [Record(hit, row) for hit in data.hits
            if {_norm(c.name) for c in hit.sheet.columns} & cell_names
            and {_norm(c.name) for c in hit.sheet.columns} & pci_names
            for row in hit.rows]
    # a cell name has letters: the IP plan row under the cell table (5G_DATA) has the site's 2G RA number there
    return [r for r in mail if re.search(r"[A-Za-z]", str(_mail_value(r, "gUtranCell") or ""))]


# -- 5G site layout ------------------------------------------------------------
# The SSIS puts L900 / L1800 / TDD on LD<site> and L2100 on LU<site>. A DEL site with 5G runs it the other way (DEL
# kgets LD49053 / LD18179 = F1+F3+F8 on eNBId 9<site>; DL-NL49053-1 / DL-NL18179-1 / DL-NL1514-1 = T1+T2 + the NR
# cells on eNBId 6<site>, fingerprint = node name): with a 5G mail sheet in the inputs (user 2026-12-10) L2100 goes
# to LD, TDD to the LU node, and the LU node takes the 5G BBU name DL-NL<site>-1, keeping its eNBId / transport.

def nr_layout(data: SiteData) -> dict | None:
    """{'ld', 'lu', 'gnb'} SSIS node names and 5G node name when the inputs carry a 5G mail sheet, else None"""
    if not _mail_records(data):
        return None
    nodes = list(_enb_ids(data))
    ld = next((n for n in nodes if re.fullmatch(r"LD\d+", str(n))), None)
    lu = next((n for n in nodes if re.fullmatch(r"LU\d+", str(n))), None)
    if not ld or not lu:
        print(f"  WARN  5G site {data.key}: no LD + LU node pair in the SSIS ({nodes}) - 4G layout and names kept")
        return None
    return {"ld": ld, "lu": lu, "gnb": f"DL-NL{lu[2:]}-1"}


def _layer_node(layout: dict, node, tdd: bool, band) -> str:
    """The node a 4G layer sits on at a 5G site: TDD on the 5G node, L2100 on LD, the rest where the SSIS has it"""
    if tdd:
        return layout["gnb"]
    if band == "L2100":
        return layout["ld"]
    return layout["gnb"] if node == layout["lu"] else node


def site_basic_sheet(data: SiteData) -> list[dict]:
    """Site_Basic; at a 5G site the LU node row becomes the 5G node DL-NL<site>-1 (Configuration_in_Node LTE_NR);
    with the 5G IP plan in the inputs its addressing replaces the SSIS one (apply_ip_plan)"""
    rows, layout = build_site_basic(data), nr_layout(data)
    for row in rows if layout else []:
        if row["eNodeBName"] == layout["lu"]:
            row.update({"eNodeBName": layout["gnb"], "Fingerprint": layout["gnb"], "Configuration_in_Node": "LTE_NR"})
    apply_ip_plan(data, rows, layout)
    return rows


# -- 5G IP plan ----------------------------------------------------------------
# The 5G mail also carries the site's IP plan (user 2026-12-10, 5G_DATA): one row per site under 'Site ID', '2G UP
# VLAN (ABIS)', '4G BBU1 UP VLAN', ... '5G VLAN', '5G GW', 'gNB IP1', 'gNB IP2', '5G Anchor GW', 'Anchor eNB IP1'. Its
# GW columns carry the prefix length ('100.110.173.97/29'), the IP columns the bare host. BBU1 (MP1) = LD node,
# BBU2 (MP2) = the 5G BBU; gNB IP1 = NR_IP, gNB IP2 = NR_ENDC_IP (X2), Anchor eNB IP1 = Anchor_ENDC_IP of LD.
# The 5G runs on the UP VLAN (DEL 5G kgets: InterfaceIPv6=NR on the UP VlanPort / Bridge=UP), so NR_PORT = tnPortId.

def ip_plan(data: SiteData) -> dict | None:
    """{normalised header: value} of the site's IP plan row, from any input sheet: the plan may have a sheet of its
    own or sit under the 5G cell table (header row inside the sheet body), None when no input has one"""
    for wb in data.workbooks:
        for sheet in wb.sheets:
            tables = [[c.name for c in sheet.columns]] if _is_plan_header([c.name for c in sheet.columns]) else []
            header = tables[0] if tables else None
            for row in sheet.rows if header else []:
                if _plan_site(row, header) == data.key:
                    return _plan_row(header, row)
            for i, row in enumerate(sheet.rows):
                if not _is_plan_header(row):
                    continue
                for below in sheet.rows[i + 1:]:
                    if _is_plan_header(below):
                        break
                    if _plan_site(below, row) == data.key:
                        return _plan_row(row, below)
    return None


def _is_plan_header(row) -> bool:
    names = {_norm(v) for v in row if v is not None}
    return {"gnbip1", "4gbbu1mpip"} <= names


def _plan_site(row, header) -> str | None:
    i = next((n for n, h in enumerate(header) if _norm(h) == "siteid"), 0)
    return re.sub(r"\.0$", "", str(row[i]).strip()) if i < len(row) and row[i] is not None else None


def _plan_row(header, row) -> dict:
    return {_norm(h): row[i] for i, h in enumerate(header) if h is not None and i < len(row) and row[i] is not None}


def _ip_gw(plan: dict, ip_key: str, gw_key: str) -> tuple[str | None, str | None]:
    """(ip/prefix, gw) from a plan pair whose GW column carries the prefix length"""
    ip, gw = (str(plan[k]).strip() if plan.get(k) else None for k in (_norm(ip_key), _norm(gw_key)))
    prefix = gw.split("/", 1)[1] if gw and "/" in gw else None
    if ip and prefix and "/" not in ip:
        ip = f"{ip}/{prefix}"
    return ip, gw.split("/", 1)[0] if gw else None


def _vlan(plan: dict, key: str):
    v = plan.get(_norm(key))
    return re.sub(r"\.0$", "", str(v).strip()) if v is not None else None


def apply_ip_plan(data: SiteData, rows: list[dict], layout: dict | None) -> None:
    """Site_Basic addressing from the 5G IP plan (see above), when an input carries it"""
    plan = ip_plan(data)
    if not plan or not rows:
        return
    names = [r["eNodeBName"] for r in rows]
    ld = next((n for n in names if re.fullmatch(r"LD\d+", str(n))), names[0])
    nr = layout["gnb"] if layout else next((n for n in names if re.fullmatch(r"LU\d+", str(n))), None)
    for row in rows:
        bbu = "4G BBU1" if row["eNodeBName"] == ld else "4G BBU2" if row["eNodeBName"] == nr else None
        if not bbu:
            continue
        for plane, (vl, ip, gw) in (("MP", ("OAM_vlan", "OAM_IP", "OAM_GW")), ("CP", ("LTE_S1_vlan", "LTE_S1_IP", "LTE_S1_GW")),
                                    ("UP", ("LTE_UP_vlan", "LTE_UP_IP", "LTE_UP_GW"))):
            a, g = _ip_gw(plan, f"{bbu} {plane} IP", f"{bbu} {plane} GW")
            if a:
                row.update({vl: _vlan(plan, f"{bbu} {plane} VLAN"), ip: a, gw: g})
        if row["eNodeBName"] == ld:
            a, g = _ip_gw(plan, "2G UP IP (ABIS)", "2G UP GW (ABIS)")
            if a:
                row.update({"ABIS_vlan": _vlan(plan, "2G UP VLAN (ABIS)"), "ABIS_IP": a, "ABIS_GW": g})
            a, g = _ip_gw(plan, "Anchor eNB IP1", "5G Anchor GW")
            if a:
                row.update({"Anchor_ENDC_IP": a, "Anchor_ENDC_GW": g})
        else:
            a, g = _ip_gw(plan, "gNB IP1", "5G GW")
            x2, _ = _ip_gw(plan, "gNB IP2", "5G GW")
            if a:
                row.update({"NR_PORT": row.get("tnPortId"), "NR_vlan": _vlan(plan, "5G VLAN"), "NR_IP": a, "NR_GW": g,
                            "NR_ENDC_IP": x2, "NR_ENDC_GW": g if x2 else None})


# AIR on the 5G BBU, as on the DEL 5G kgets: FRU AAS-S<n>_N1, RiLink S<n>_N1-1 on baseband RiPort K / L / M, DATA_1
NR_RI_PORTS = "KLM"


def radio_hw_sheet(data: SiteData) -> list[dict]:
    """Radio_HW; at a 5G site the radios follow their layer (nr_layout) and the NR cells' AIRs are added"""
    rows, layout = build_radio_hw(data), nr_layout(data)
    if layout:
        tdd = {(c["eNodeBName"], c["sectorEquipmentFunctionId"]) for c in build_lte_cell(data)
               if c["Eutrancell_Type"] == "TDD"}
        for row in rows:
            row["eNodeBName"] = _layer_node(layout, row["eNodeBName"],
                                            (row["eNodeBName"], row["sectorEquipmentFunctionId"]) in tdd, row.get("Tech"))
    for cell in build_nr_cell(data):
        sef = cell.get("sectorEquipmentFunctionId")
        n = int(re.match(r"S(\d+)_", sef).group(1)) if sef and re.match(r"S(\d+)_", sef) else 0
        if not n or n > len(NR_RI_PORTS) or any(r["sectorEquipmentFunctionId"] == sef for r in rows):
            continue
        rows.append({
            "eNodeBName": cell["gNodeBName"], "Configuration_in_Node": "LTE_NR", "sectorEquipmentFunctionId": sef,
            "Tech": "NR", "Radio_Type": cell["Radio_Type"], "Radio_UnitId": f"AAS-{sef}", "riLinkId": f"{sef}-1",
            "RiPort_BB": NR_RI_PORTS[n - 1], "RiPort_Radio": "DATA_1",
        })
    _warn_shared_ports(rows)
    return rows


def lte_cell_sheet(data: SiteData) -> list[dict]:
    """LTE-CELL; at a 5G site the cells follow their layer (nr_layout), enbId = their node's eNBId"""
    rows, layout = build_lte_cell(data), nr_layout(data)
    if layout:
        enbs = _enb_ids(data)
        for row in rows:
            node = _layer_node(layout, row["eNodeBName"], row["Eutrancell_Type"] == "TDD", band_label(row["earfcndl"]))
            row["eNodeBName"], row["enbId"] = node, enbs.get(layout["lu"] if node == layout["gnb"] else node)
    return rows


def build_nr_cell(data: SiteData) -> list[dict]:
    """One row per NR cell of the 5G mail sheet (NR_MAIL_COLUMNS), the rest as on the DEL 4G+5G kgets"""
    mail = _mail_records(data)
    if not mail:
        return []
    layout = nr_layout(data)
    lte = lte_cell_sheet(data)
    tdd = [c for c in lte if c["Eutrancell_Type"] == "TDD"]
    nodes = [r["eNodeBName"] for r in site_basic_sheet(data)]
    gnb = layout["gnb"] if layout else tdd[0]["eNodeBName"] if tdd else (nodes[-1] if nodes else None)
    node_cells = [c for c in lte if c["eNodeBName"] == gnb] or lte
    first = lambda key: next((c[key] for c in node_cells if c.get(key)), None)
    if not tdd:
        print(f"  WARN  NR-CELL: no TDD cells on site {data.key} - gNodeBName {gnb} (last 4G node), check it")

    rows, seen = [], set()
    for record in mail:
        cell = str(_mail_value(record, "gUtranCell")).strip()
        if cell in seen:
            continue
        seen.add(cell)
        n = _sector_number(cell, _mail_value(record, "Cell"))
        rows.append({
            "gNodeBName": gnb,
            "gUtranCell": cell,
            "Radio_Type": NR_RADIO_TYPE,
            "gNBId": _mail_value(record, "gNBId"),
            "sectorEquipmentFunctionId": f"S{n}_N1" if n else None,
            "nRSectorCarrierId": f"S{n}_N11" if n else None,
            "cellLocalId": 310 + n if n else None,
            "nRPCI": _mail_value(record, "nRPCI"),
            "nRTAC": first("tac"),
            "rachRootSequence": _mail_value(record, "rachRootSequence"),
            **NR_FIXED,
            "Latitude": first("Latitude"),
            "Longitude": first("Longitude"),
            "SetID": _mail_value(record, "SetID"),
        })
    return rows


BUILDERS = {
    "Site_Basic": site_basic_sheet,
    "Radio_HW": radio_hw_sheet,
    "LTE-CELL": lte_cell_sheet,
    "NR-CELL": build_nr_cell,
}
