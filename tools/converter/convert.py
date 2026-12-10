"""Orchestration: site + circle + input folder -> one template workbook.

`convert_site()` is the whole public API and takes no Django objects, so
LTE_Integration_Scripting_Automtion can call it from a view later by handing
over the uploaded files' paths.
"""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from . import template as tpl
from .kget import discover_kgets, kgets_for
from .sitedata import SiteData, available_sites, collect
from .ssis import Naming, discover_inputs, site_candidates
from .writer import write_workbook

# circle -> mapping module, named relative to this package so the same code
# imports cleanly whether it is reached as 'converter' (the CLI puts the folder
# on sys.path) or as 'Converter.converter' (the Django app). One module per
# circle because the source documents themselves differ, not just the column
# spellings: AP delivers wide SSIS exports, HR circle-wide master RF data, DEL
# tall SSIS exports with two 4G nodes per site.
MAPPINGS = {"AP": ".mapping_ap", "HR": ".mapping_hr", "DEL": ".mapping_del",
            "DEL_VI": ".mapping_del_vi", "MAG_VI": ".mapping_mag_vi",
            "MP_VI": ".mapping_mp_vi", "RJ_VI": ".mapping_rj_vi"}


def _naming(mapping) -> Naming:
    """How this circle's mapping says its node names spell the site id."""
    return Naming(
        strip_node_prefix=bool(getattr(mapping, "STRIP_NODE_PREFIX", True)),
        numeric_site_ids=bool(getattr(mapping, "NUMERIC_SITE_IDS", False)),
        key_columns=tuple(getattr(mapping, "KEY_COLUMNS", ()) or ()),
        vi_node_prefix=bool(getattr(mapping, "VI_NODE_PREFIX", False)),
    )


def naming_for(circle: str) -> Naming:
    """`Naming` for a circle, for callers that list sites before converting."""
    try:
        return _naming(_load_mapping(circle))
    except UnknownCircle:
        return Naming()


class UnknownCircle(Exception):
    pass


class SiteNotFound(Exception):
    pass


@dataclass
class ColumnCoverage:
    sheet: str
    column: str
    filled: int
    total: int
    note: str = ""

    @property
    def state(self) -> str:
        if self.total == 0:
            return "no rows"
        if self.filled == self.total:
            return "filled"
        return "empty" if self.filled == 0 else f"{self.filled}/{self.total} rows"

    @property
    def is_gap(self) -> bool:
        """True only when no row got a value.

        A partly-filled column is normal rather than a gap: Site_Basic carries
        one row per node, so the 4G transport columns are empty on the 5G row
        and vice versa, and TDD cells have no earfcnul.
        """
        return self.total > 0 and self.filled == 0

    @property
    def is_partial(self) -> bool:
        return 0 < self.filled < self.total


@dataclass
class ConversionResult:
    site: str                      # the site id, e.g. HY9532
    circle: str
    output: Path
    rows: dict[str, int]
    requested: str = ""            # what the caller passed, if it differed
    coverage: list[ColumnCoverage] = field(default_factory=list)
    sources: dict[str, str] = field(default_factory=dict)

    def report(self) -> str:
        asked = (f"   (from {self.requested})"
                 if self.requested and self.requested.upper() != self.site else "")
        lines = [
            f"site   : {self.site}{asked}   circle: {self.circle}",
            f"output : {self.output}",
            "",
            "rows written:",
        ]
        for sheet, n in self.rows.items():
            lines.append(f"  {sheet:<12} {n}")

        lines += ["", "coverage:"]
        for sheet in self.rows:
            cov = [c for c in self.coverage if c.sheet == sheet]
            gaps = [c for c in cov if c.is_gap]
            partial = [c for c in cov if c.is_partial]
            if not self.rows[sheet]:
                why = next((c.note for c in cov if c.note), "")
                lines.append(f"  {sheet} - no rows"
                             + (f" - {why}" if why else
                                " (site has no data of this kind)"))
                continue
            lines.append(f"  {sheet} - {len(cov) - len(gaps)}/{len(cov)} columns carry data")
            for c in gaps:
                note = f"  - {c.note}" if c.note else ""
                lines.append(f"      EMPTY  {c.column:<26}{note}")
            for c in partial:
                lines.append(f"      part   {c.column:<26}  {c.state}")
        return "\n".join(lines)


def _load_mapping(circle: str):
    circle = circle.strip().upper()
    if circle not in MAPPINGS:
        raise UnknownCircle(
            f"No mapping for circle {circle!r}. Available: {sorted(MAPPINGS)}. "
            "Add one by copying converter/mapping_ap.py."
        )
    return importlib.import_module(MAPPINGS[circle], package=__package__)


#: Columns of the LTE tool's RF_Data_Scripting_Template that the reference copy here (gitignored, not in the repo) does
#: not have yet, as (column, the column it follows): Site_Basic Broker_IP, the BSC broker address of the GSM AbisIp,
#: after ABIS_GW as in the Airtel KK / AS / NE / RJ RF data. Empty unless the circle's mapping fills it.
TEMPLATE_ADDITIONS = {
    "Site_Basic": (("Broker_IP", "ABIS_GW"),),
}

#: Vi circles (user 2026-11-21): Site_Basic also carries the Bridge configuration the LTE tool's SiteBasic is built from
#: (MP_Vi mp_vi_site_basic_bridge, as KK / AS / NE / RJ: a bridge only when its VLAN is filled) right after
#: Bridge_tnPortId, and the BSC broker column is named BSC_Broker_IP (as RJ_Vi, 2026-11-14). Empty unless the circle's
#: mapping fills them - the plans carry no bridge data, the integrator fills them.
VI_CIRCLES = {"DEL_VI", "MAG_VI", "MP_VI", "RJ_VI"}
#: PTP_GM_IP (user 2026-12-02): the PtpBcOcPort grandmaster, right after LTE_UP_GW_V4 - it differs per site; blank =
#: the LTE tool's default for the circle (RJ_Vi 2400:5200:a000::9:1a00:4e, filled by mapping_rj_vi).
VI_TEMPLATE_ADDITIONS = {
    "Site_Basic": (("Bridge_CP_vlan", "Bridge_tnPortId"), ("Bridge_UP_vlan", "Bridge_CP_vlan"),
                   ("Bridge_OAM_vlan", "Bridge_UP_vlan"), ("Bridge_ABIS_vlan", "Bridge_OAM_vlan"),
                   ("PTP_GM_IP", "LTE_UP_GW_V4")),
}
VI_TEMPLATE_RENAMES = {"Site_Basic": {"Broker_IP": "BSC_Broker_IP"}}


#: Airtel circles (user 2026-12-09): the converter output is the Airtel KK / NE / AS / RJ RF data layout exactly - as
#: JPR800 RF Plan (RJ) / SMG301_RF_Data_Scripting_Template (KK): Site_Basic with 'Site Name', Bridge / PIU columns and
#: Broker_IP (no Vi *_V4 columns), LTE-CELL as KK plus GSM_Sector_Name (the GSM sector of the L900 cell's sector, as
#: RJ_Vi; the LTE tool names the GsmSector after it). Radio_HW / NR-CELL are the template's (= KK's).
AIRTEL_LAYOUT = {
    "Site_Basic": ["Site Name", "eNodeBName", "Fingerprint", "ENM", "Phy SiteID/Userlabel", "Configuration_in_Node",
                   "BB_Type", "eNBId", "fieldReplaceableUnitId", "tnPortId", "Bridge_tnPortId", "PIU_tnPortId",
                   "Bridge_OAM_vlan", "Bridge_CP_vlan", "Bridge_UP_vlan", "Bridge_ABIS_vlan", "OAM_vlan", "OAM_IP",
                   "OAM_GW", "LTE_S1_vlan", "LTE_S1_IP", "LTE_S1_GW", "LTE_UP_vlan", "LTE_UP_IP", "LTE_UP_GW",
                   "ABIS_vlan", "ABIS_IP", "ABIS_GW", "Broker_IP", "NR_PORT", "NR_vlan", "NR_IP", "NR_GW",
                   "NR_ENDC_IP", "NR_ENDC_GW", "Anchor_ENDC_IP", "Anchor_ENDC_GW", "Anchor Gnb ID", "Anchor NR IP"],
    "LTE-CELL": ["eNodeBName", "eUtranCellFDDId", "Eutrancell_Type", "Configuration_in_Node", "Script_Required",
                 "sectorEquipmentFunctionId", "sectorCarrierId", "enbId", "earfcndl", "earfcnul", "dlChannelBandwidth",
                 "ulChannelBandwidth", "Latitude", "Longitude", "cellId", "physicalLayerCellIdGroup",
                 "physicalLayerSubCellId", "tac", "rachRootSequence", "configuredMaxTxPower", "noOfTxAntennas",
                 "noOfRxAntennas", "crsGain", "MME", "GSM_Sector_Name", "No Of TRX"],
}
#: LTE-CELL of every circle, Vi included (user 2026-12-09): GSM_Sector_Name, then No Of TRX next to it - the GSM Trx of
#: the sector per band ('G900-2,G1800-1' = 2 G900 Trx on the L900 SEF + 1 G1800 Trx on the L1800 SEF), read by the
#: LTE tool on the L900 cell; blank = the circle's default Trx
GSM_TRX_COLUMNS = {"LTE-CELL": ("GSM_Sector_Name", ("No Of TRX", "GSM_Sector_Name"))}
GSM_TRX_NOTES = {"LTE-CELL": {"No Of TRX": "No Trx plan for the cell's GSM sector in the inputs, or not the L900 cell of "
                                            "a GSM sector - blank = the LTE tool's default Trx (fill e.g. G900-2,G1800-1)."}}
#: the mappings key the site as 'Site ID'; the RF names that column 'Site Name' in every circle (user 2026-12-10)
SITE_NAME_RENAMES = {"Site_Basic": {"Site ID": "Site Name"}}
#: coverage notes of the Airtel layout's columns a circle's mapping says nothing about
_BRIDGE_NOTE = "Bridge / PIU: not in the SSIS / plan - the integrator fills it for a bridged site (blank = no bridge)."
AIRTEL_NOTES = {
    "Site_Basic": {"PIU_tnPortId": _BRIDGE_NOTE, "Bridge_OAM_vlan": _BRIDGE_NOTE, "Bridge_CP_vlan": _BRIDGE_NOTE,
                   "Bridge_UP_vlan": _BRIDGE_NOTE, "Bridge_ABIS_vlan": _BRIDGE_NOTE,
                   "Broker_IP": "No BSC broker in the inputs (2G SSIS bscBrokerIpAddress) or no Abis on the node."},
    "LTE-CELL": {"GSM_Sector_Name": "No GSM sector for the cell's sector in the inputs (2G SSIS gsmSectorName), "
                                    "or not an L900 cell."},
}


def with_extra_columns(columns: list[str], extra) -> list[str]:
    """`columns` plus `extra` - names (appended) or (name, after) pairs (inserted after that column, appended when
    it is missing); names already there are kept where they are."""
    out = list(columns)
    for item in extra:
        name, after = (item, None) if isinstance(item, str) else item
        if name in out:
            continue
        if after in out:
            out.insert(out.index(after) + 1, name)
        else:
            out.append(name)
    return out


def _frame(columns: list[str], rows: list[dict]) -> pd.DataFrame:
    """Rows as a frame with exactly the template's columns, in order."""
    return pd.DataFrame([{c: r.get(c) for c in columns} for r in rows],
                        columns=columns)


def _coverage(sheet: str, columns: list[str], df: pd.DataFrame,
              unmapped: dict) -> list[ColumnCoverage]:
    out = []
    for c in columns:
        filled = int(df[c].notna().sum()) if len(df) else 0
        notes = unmapped.get(sheet, {})
        # '*' gives one reason for a whole sheet, for circles whose inputs
        # cannot fill it at all.
        out.append(ColumnCoverage(sheet=sheet, column=c, filled=filled,
                                  total=len(df),
                                  note=notes.get(c) or notes.get("*", "")))
    return out


def convert_site(site: str, circle: str, input_folder: Path,
                 output_folder: Path | None = None,
                 template_path: Path | None = None) -> ConversionResult:
    """Convert one site's data into the integration-script template.

    `input_folder` is scanned for every .xlsx except the template and Excel's
    '~$' lock files, so adding another SSIS file for the circle needs no
    argument change.
    """
    input_folder = Path(input_folder)
    # reference/ first: over the API the inputs are uploaded into a job folder
    # that has no template, and a template uploaded alongside them is not the
    # fixture this app formats its output from.
    template_path = (Path(template_path) if template_path
                     else tpl.find_template(tpl.REFERENCE_DIR, input_folder))
    schema = tpl.load_schema(template_path)
    mapping = _load_mapping(circle)

    inputs = discover_inputs(input_folder, template=template_path)
    if not inputs:
        raise FileNotFoundError(f"No input workbooks found in {input_folder}")

    rules = _naming(mapping)
    data, workbooks = collect(site, inputs, rules)
    # kgets (.txt / .log) of the site's running nodes, for a mapping that reads them (MP_Vi: the existing FDD node)
    if getattr(mapping, "READS_KGETS", False) and data.hits:
        data.kgets = kgets_for(data.key, discover_kgets(input_folder))
    if not data.hits:
        known = sorted(available_sites(workbooks, rules))
        raise SiteNotFound(
            f"Site {site!r} (matched as {sorted(site_candidates(site, rules))}) is not in any input "
            f"workbook in {input_folder}.\nSites present: {known}"
        )

    output_folder = Path(output_folder) if output_folder else input_folder / "output"
    output_folder.mkdir(parents=True, exist_ok=True)
    # Named for the site id, never for whatever spelling the caller used:
    # 'LHY9532' is the LTE node and 'AP-NLHY9532-1' the NR node, so naming the
    # file after either would label a site-level artefact with one node's name.
    out_path = output_folder / tpl.output_filename(data.key, circle)

    sheet_rows, sheet_columns, coverage, row_counts = {}, {}, [], {}
    for sheet in tpl.REQUIRED_SHEETS:
        columns = schema.columns(sheet)
        # Columns the reference template lacks: the LTE tool's own (TEMPLATE_ADDITIONS, every circle) and a circle's
        # (mapping EXTRA_COLUMNS, RJ_Vi: BSC, GSM sector names)
        # a circle may name an added column its own way (RJ_Vi: Broker_IP -> BSC_Broker_IP)
        vi = circle.strip().upper() in VI_CIRCLES
        renames = dict(VI_TEMPLATE_RENAMES.get(sheet, {}) if vi else {})
        renames.update(getattr(mapping, "TEMPLATE_RENAMES", {}).get(sheet, {}))
        additions = tuple((renames.get(name, name), after) for name, after in TEMPLATE_ADDITIONS.get(sheet, ()))
        if vi:
            additions += VI_TEMPLATE_ADDITIONS.get(sheet, ())
        columns = with_extra_columns(columns, additions + tuple(getattr(mapping, "EXTRA_COLUMNS", {}).get(sheet, ()))
                                     + GSM_TRX_COLUMNS.get(sheet, ()))
        rows = mapping.BUILDERS[sheet](data)
        if not vi and sheet in AIRTEL_LAYOUT:
            # Airtel circle: the KK / RJ RF data layout, whatever the reference template holds
            columns = list(AIRTEL_LAYOUT[sheet])
        moved = SITE_NAME_RENAMES.get(sheet, {})
        if moved:
            columns = [moved.get(c, c) for c in columns]
            rows = [{moved.get(k, k): v for k, v in r.items()} for r in rows]
        sheet_rows[sheet] = rows
        sheet_columns[sheet] = columns
        row_counts[sheet] = len(rows)
        notes = {**mapping.UNMAPPED, **({sheet: {**GSM_TRX_NOTES[sheet], **mapping.UNMAPPED.get(sheet, {})}}
                                       if sheet in GSM_TRX_NOTES else {})}
        if not vi and sheet in AIRTEL_NOTES:
            notes = {**notes, sheet: {**AIRTEL_NOTES[sheet], **notes.get(sheet, {})}}
        coverage += _coverage(sheet, columns, _frame(columns, rows), notes)

    # Written by cloning the template so its colours, fonts, borders, column
    # widths and freeze panes carry over; pandas' writer would drop all of it.
    write_workbook(template_path, out_path, sheet_rows, sheet_columns)

    return ConversionResult(site=data.key, requested=site, circle=circle.upper(),
                            output=out_path, rows=row_counts, coverage=coverage,
                            sources=dict(data.sources))
