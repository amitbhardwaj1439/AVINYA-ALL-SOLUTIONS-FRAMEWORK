"""Full PRE/POST comparison of two kget_mom logs.

Every MO of both logs is matched by its LDN (below ManagedElement) and every configurable attribute is compared
(readOnly state is only compared where the audit-only sections ask for it). PRE is the reference, POST is the site
being corrected. When PRE and POST are different sites the PRE names are moved onto the POST site first (node
name, site token in cell/profile names, own eNBId/gNBId in relation ids), so 'the same' MO compares as one.

A site of several BBUs (one kget per node): pair_bbus gives every POST node its PRE node(s). Two PRE BBUs on one POST
node (BBU swap / consolidation) are each moved onto the POST node and merged into one PRE before the comparison.
"""
from __future__ import annotations

import itertools
import re
from collections import OrderedDict
from dataclasses import dataclass, field

from .kget_parser import KgetData

# ---------------------------------------------------------------------------------------------------- sections
LTE_GPL, NR_GPL, FEATURE, EUTRAN_FREQ, SSB_FREQ = "LTE GPL", "NR GPL", "FeatureState", "Eutranfrequency", "ssbFrequency"
EUTRAN_FREQ_REL, GUTRAN_FREQ_REL, GERAN_FREQ_REL, CELL_REL = ("EutranfreqRelation", "GutranfreqRelation",
                                                              "GeranFreqRelation", "CellRelation")
OTHER = "Other"
CORRECTION_SECTIONS = [LTE_GPL, FEATURE, EUTRAN_FREQ, SSB_FREQ, EUTRAN_FREQ_REL, GUTRAN_FREQ_REL, GERAN_FREQ_REL,
                       CELL_REL, NR_GPL]

CELL_RELATIONS = {"EUtranCellRelation", "GUtranCellRelation", "GeranCellRelation", "NRCellRelation", "UtranCellRelation"}
NEIGHBOURS = {"ExternalENodeBFunction", "ExternalEUtranCellFDD", "ExternalEUtranCellTDD", "TermPointToENB",
              "ExternalGNodeBFunction", "ExternalGUtranCell", "TermPointToGNB", "ExternalGeranCell", "ExternalUtranCellFDD",
              "ExternalUtranCellTDD", "ExternalNRCellCU", "ExternalGNBCUCPFunction", "TermPointToGNodeB",
              "TermPointToENodeB", "ExternalBroadcastPLMNInfo", "ExternalGNBDUFunction", "TermPointToGNBDU"}
FREQ_CLASSES = {"EUtranFrequency", "GeranFrequency", "GeranFreqGroup", "UtranFrequency", "UtranFrequencyTDD"}
SSB_CLASSES = {"GUtranSyncSignalFrequency", "NRFrequency"}
NR_TOPS = {"GNBDUFunction", "GNBCUCPFunction", "GNBCUUPFunction"}
# links the node builds from live traffic / signalling - compared, never created
RUNTIME = {"TermPointToSGW", "GtpPath", "SctpAssociation", "X2ULink", "S1ULink", "RpUserPlaneLink", "XnULink",
           "F1ULink", "NgULink", "TermPointToAmf", "TermPointToMme"}
# values that belong to the site itself: audited, corrected only when PRE and POST are the same site
SITE_DATA = {"latitude", "longitude", "altitude", "cellid", "celllocalid", "nci", "enbid", "gnbid", "gnbidlength",
             "tac", "nrtac", "physicallayercellid", "physicallayercellidgroup", "physicallayersubcellid", "nrpci",
             "rachrootsequence", "earfcn", "earfcndl", "earfcnul", "arfcndl", "arfcnul", "ssbfrequency",
             "enodebplmnid", "plmnid", "userlabel", "primaryplmnreserved", "ipv4address", "ipv6address",
             # the cell's own carrier: bandwidth and serving frequency (HSN143-1 40 MHz vs PRE KK-NLMYE883-2 100 MHz:
             # "bSChannelBwDL must be equal to bSChannelBwUL", NRCellCU nRFrequencyRef -> NRCellRelation mismatch)
             "dlchannelbandwidth", "ulchannelbandwidth", "channelbandwidth", "bschannelbwdl", "bschannelbwul",
             "nrfrequencyref",
             # RF planning / per-neighbour tuning of the site (CTG043-1 vs PRE RJ-NLFENC01-1: cellIndividualOffsetEUtran /
             # qOffsetCellEUtran of the own-cell relations and cellRange were set to the reference site's values)
             "cellrange", "cellindividualoffset", "cellindividualoffseteutran", "cellindividualoffsetnr",
             "qoffsetcell", "qoffsetcelleutran", "qoffsetcellnr", "coverageindicator"}
# a cross-site value pointing into these is the site's own wiring (SectorCarrier rfBranchRxRef -> its AntennaUnitGroup)
SITE_REF_TOPS = ("Equipment=", "Transport=", "NodeSupport=", "SystemFunctions=")

# audit-only sections (compared, never corrected) - the hgetc commands of the request, applied to the kget:
# MO pattern = regex on the RDN (on the LDN when it has a comma), attribute pattern = regex search on the name
INFO_SPECS = {
    "eNBInfo": [(r"enodebfunction=1$", r"enbid|enodebplmnid")],
    "gNBInfo": [(r"^GNB.*Function", r"pLMNId|gnbid")],
    "LTE_CELL_DATA": [
        (r"^EUtranCell.DD", r"^administrativeState$|^operationalState$|^tac$|^userlabel$|^freqband$|^dlChannelBandwidth"
                            r"|^earfcndl$|^ulChannelBandwidth|^earfcnul$|^channelBandwidth$|^earfcn$|^cellid$"
                            r"|^primaryPlmnReserved$|^physicalLayerCellId$|^physicalLayerCellIdGroup$"
                            r"|^physicalLayerSubCellId$|^rachRootSequence$|^noOfPucchSrUsers$|^cellSubscriptionCapacity$"),
        (r"ENodeBFunction=1,SectorCarrier=", r"reservedBy|noOfRxAntennas|noOfTxAntennas|configuredMaxTxPower|sectorFunctionRef"),
    ],
    "NR_CELL_DATA": [
        (r"NRCellDU=", r"^administrativeState$|^cellLocalId$|^ssbFrequency$|^bandListManual$|^operationalState$|^nRPCI$"
                       r"|^rachRootSequence$|^nRTAC$|^userLabel"),
        (r"^NRSectorCarrier=", r"reservedBy|noOfUsedRxAntennas$|noOfUsedTxAntennas$|configuredMaxTxPower"
                               r"|sectorEquipmentFunctionRef|arfcnDL$|^bSChannelBwDL$"),
    ],
}


def _mo_match(pattern: str, ldn: str) -> bool:
    """moshell rule (as in the KK XML engine): plain pattern = regex on the RDN, pattern with a comma = regex on the
    LDN with the match ending inside the MO's own RDN"""
    if "," in pattern:
        return re.search(f"(?:{pattern})[^,]*$", ldn, re.I) is not None
    return re.search(pattern, ldn.rsplit(",", 1)[-1], re.I) is not None


def classes_of(ldn: str) -> list[str]:
    return [p.split("=", 1)[0] for p in ldn.split(",")] if ldn else ["ManagedElement"]


def section_of(ldn: str) -> str:
    cls = classes_of(ldn)
    chain = set(cls)
    if cls[-1] == "FeatureState" and "Lm" in chain:
        return FEATURE
    if chain & (CELL_RELATIONS | NEIGHBOURS):
        return CELL_REL
    if "EUtranFreqRelation" in chain:
        return EUTRAN_FREQ_REL
    if chain & {"GUtranFreqRelation", "NRFreqRelation"}:
        return GUTRAN_FREQ_REL
    if chain & {"GeranFreqGroupRelation", "GeranFreqRelation"}:
        return GERAN_FREQ_REL
    if chain & SSB_CLASSES:
        return SSB_FREQ
    if chain & FREQ_CLASSES:
        return EUTRAN_FREQ
    if chain & RUNTIME:
        return OTHER
    if cls[0] == "ENodeBFunction":
        return LTE_GPL
    if cls[0] in NR_TOPS:
        return NR_GPL
    return OTHER


# ---------------------------------------------------------------------------------------------------- values
def text(v) -> str:
    """value -> one comparable / printable line (structs 'm=v,m=v', sequences space separated, struct lists ';')"""
    if v is None:
        return ""
    if isinstance(v, dict):
        return ",".join(f"{k}={text(x)}" for k, x in v.items())
    if isinstance(v, list):
        if v and isinstance(v[0], dict):
            return ";".join(text(x) for x in v)
        return " ".join(str(x) for x in v)
    return re.sub(r"\s+", " ", str(v)).strip()


def _subst(v, rules):
    if isinstance(v, dict):
        return OrderedDict((k, _subst(x, rules)) for k, x in v.items())
    if isinstance(v, list):
        return [_subst(x, rules) for x in v]
    if isinstance(v, str):
        for rx, rep in rules:
            v = rx.sub(rep, v)
    return v


def site_token(node: str) -> str:
    """'KK-NLAAZAD1-1' -> 'AAZAD1', LTE-only BBU 'KK-LMYE883-1' -> 'MYE883' (technology prefix NL / L taken off)"""
    chunks = str(node).split("-")
    if len(chunks) >= 2 and chunks[1]:
        c = chunks[1]
        m = re.match(r"^(NL|L)(?=[A-Za-z]{2})", c)
        if m:
            return c[m.end():]
        return c[2:] if c[:2].isalpha() and len(c) > 2 else c
    return ""


def _own_ids(data: KgetData):
    enb = str((data.mos.get("ENodeBFunction=1") or {}).get("eNBId", "")).strip()
    gnb = ""
    for top in ("GNBCUCPFunction=1", "GNBDUFunction=1", "GNBCUUPFunction=1"):
        gnb = str((data.mos.get(top) or {}).get("gNBId", "")).strip()
        if gnb:
            break
    return enb, gnb


def _own_cell_numbers(mos, enb: str) -> dict:
    """LDN of an own cell -> its global number: ECI (eNBId*256 + cellId) for LTE cells, nCI for NR cells.
    ANR/EN-DC ids of relations to the own cells are made from these ('auto51105546')."""
    out = {}
    for k, v in mos.items():
        if re.match(r"^ENodeBFunction=1,EUtranCell[FT]DD=[^,]+$", k) and enb.isdigit():
            cid = str(v.get("cellId", "")).strip()
            if cid.isdigit():
                out[k] = str(int(enb) * 256 + int(cid))
        elif re.match(r"^GNBCUCPFunction=1,NRCellCU=[^,]+$", k):
            nci = str(v.get("nCI", "")).strip()
            if nci.isdigit():
                out[k] = nci
    return out


def _number_rule(a: str, b: str):
    """whole-number occurrence of a (any zero padding) -> b with the same width"""
    return (re.compile(rf"(?<![0-9])0*{re.escape(a)}(?![0-9])"), lambda m, b=b: b.zfill(len(m.group(0))))


# ---------------------------------------------------------------------------------------------------- result
@dataclass
class Item:
    """one compared attribute (or struct member) of one MO"""
    section: str
    ldn: str
    attr: str
    member: str          # '' or struct member name
    pre: str
    post: str
    status: str          # OK | NOT OK | Missing
    info: str = ""       # audit-only sheet name, '' for correctable sections


@dataclass
class AuditResult:
    pre: KgetData
    post: KgetData
    pre_mos: "OrderedDict[str, OrderedDict]"      # PRE moved onto the POST site
    cross_site: bool
    items: list = field(default_factory=list)
    missing_mos: list = field(default_factory=list)     # LDNs only in PRE (eligible or not)
    new_mos: list = field(default_factory=list)         # LDNs only in POST
    skipped_neighbours: int = 0
    mapping: list = field(default_factory=list)         # (from, to) applied to PRE
    template_cells: list = field(default_factory=list)  # (lone POST cell, [PRE cells], MOs checked, values that differ)
    node_managed: int = 0                               # relation values rewritten by the node - not compared
    pres: list = field(default_factory=list)            # the PRE node(s) of this POST node
    bbu_links: int = 0                                  # links between the PRE BBUs (one node in POST) - not compared
    bbu_diffs: list = field(default_factory=list)       # values the PRE BBUs have different (first PRE BBU taken)

    @property
    def node(self) -> str:
        return self.post.node


def _readonly(mom, ldn, attr) -> bool:
    info = mom.attr(mom.class_key(ldn), attr)
    return bool(info and "readOnly" in info[2])


def _is_key(mom, ldn, attr) -> bool:
    cls = classes_of(ldn)[-1]
    if attr.lower() == (cls[0].lower() + cls[1:] + "Id").lower():
        return True
    info = mom.attr(mom.class_key(ldn), attr)
    return bool(info and "key" in info[2])


def _intra_site(ldn: str, attrs: dict, own: set) -> bool:
    """cross-site: a relation / neighbour definition is comparable only if it points to the own site
    (own = POST eNBId, gNBId and the ECI/nCI of its cells, without leading zeros)"""
    cls = classes_of(ldn)
    rdns = ldn.split(",")
    ids = [r.split("=", 1)[1] for r, c in zip(rdns, cls) if c in CELL_RELATIONS | NEIGHBOURS]
    if "NRCellRelation" in cls:
        ref = text(attrs.get("nRCellRef", ""))
        return ",NRCellCU=" in ref and "External" not in ref
    if "GeranCellRelation" in cls or "ExternalGeranCell" in cls:
        return False
    for i in ids:
        parts = i.split("-")
        if len(parts) >= 2:                                   # 40445-<eNBId>-<cellId>, 40445-<gNBId>
            if parts[1].lstrip("0") in own:
                continue
            return False
        nums = [n.lstrip("0") for n in re.findall(r"\d+", i)]
        if i.lower().startswith("auto") and nums:             # auto404_45_2_<eNBId>, auto<ECI>
            if nums[-1] in own:
                continue
            return False
        # plain ids (ExternalBroadcastPLMNInfo=1, TermPointToENodeB=auto1): the parent decides
    return True


CELL_CLASSES = re.compile(r"^(?:ENodeBFunction=[^,]+,EUtranCell[FT]DD|GNBCUCPFunction=[^,]+,NRCellCU"
                          r"|GNBDUFunction=[^,]+,NRCellDU)=[^,]+$")


def _pair_cells(pre_mos, post_mos, token: str) -> list:
    """PRE cells without a POST cell of the same name -> the POST cell of the same class with the same site id and
    sector suffix (KK_5_EE_T1_OM_6_xxxxBGR583_A = KK_5_EE_T1_OM_5_xxxxBGR583_A: site BGR583, 1st sector). Only a
    unique match on both sides is taken, so cells of two bands on one sector (KK_E_F1_.._A / KK_E_F3_.._A) are never
    paired by this rule."""
    if not token:
        return []

    def key(ldn):
        cls, _, cid = ldn.rpartition("=")              # cls = 'GNBCUCPFunction=1,NRCellCU'
        m = re.search(r"_([A-Za-z0-9])$", cid)
        return (cls, m.group(1).upper()) if token in cid and m else None

    lone_pre = [k for k in pre_mos if CELL_CLASSES.match(k) and k not in post_mos]
    lone_post = [k for k in post_mos if CELL_CLASSES.match(k) and k not in pre_mos]
    by_pre, by_post = {}, {}
    for k in lone_pre:
        by_pre.setdefault(key(k), []).append(k)
    for k in lone_post:
        by_post.setdefault(key(k), []).append(k)
    return [(a[0], by_post[g][0]) for g, a in by_pre.items() if g and len(a) == 1 and len(by_post.get(g, [])) == 1]


def _cell_stem(ldn: str) -> str:
    """cell LDN without its sector: KK_E_F1_OM_BG1359A_A / ..B_B -> KK_E_F1_OM_BG1359, ..xxxxBG1359_C -> ..xxxxBG1359
    (class prefix kept) - cells of one band / layer of the site"""
    return re.sub(r"[A-Z]?_[A-Za-z0-9]$", "", ldn)


def _template_cells(pre_mos, post_mos) -> list:
    """POST cells without a PRE cell (BG1359 has 3 NR cells, the PRE site 2) are checked against the PRE cells of the same
    class and layer: every value all of them (2 or more) have the same - the cell's own name taken out - becomes the
    PRE value of the lone cell and of the same MO below it (DESManagementFunction=1, NRFreqRelation=..). Site data and
    cell relations / neighbours are left out. -> [(lone POST cell, [PRE cells], synthesized {ldn: attrs}, attrs that
    differ between the PRE cells)]"""
    out = []
    lone = [k for k in post_mos if CELL_CLASSES.match(k) and k not in pre_mos]
    for cell in lone:
        tpl = [k for k in pre_mos if CELL_CLASSES.match(k) and k in post_mos and _cell_stem(k) == _cell_stem(cell)]
        if len(tpl) < 2:
            continue
        names = [t.rsplit("=", 1)[1] for t in tpl]
        rx = [re.compile(rf"(?<![\w-]){re.escape(n)}(?![\w-])") for n in names]
        rels = None                                   # relative paths every template cell has
        for t in tpl:
            mine = {k[len(t):] for k in pre_mos if k == t or k.startswith(t + ",")}
            rels = mine if rels is None else rels & mine
        synth, differ = OrderedDict(), 0
        own = cell.rsplit("=", 1)[1]
        for rel in sorted(rels, key=lambda r: (r.count(","), r)):   # set: same order on every run
            if set(classes_of(rel.lstrip(","))) & (CELL_RELATIONS | NEIGHBOURS):
                continue
            vals = [pre_mos[t + rel] for t in tpl]
            attrs = OrderedDict()
            for a in vals[0]:
                if a.lower() in SITE_DATA or any(a not in v for v in vals):
                    continue
                norm = {text(_subst(v[a], [(r, "\x00")])) for v, r in zip(vals, rx)}
                if len(norm) == 1:
                    attrs[a] = _subst(_subst(vals[0][a], [(rx[0], "\x00")]), [(re.compile("\x00"), own)])
                else:
                    differ += 1
            if attrs or cell + rel in post_mos:          # nothing in common and not on POST: nothing to create
                synth[cell + rel] = attrs
        out.append((cell, tpl, synth, differ))
    return out


# relation values the node's own optimisation functions rewrite (lastModification of the POST relation): a correction
# would be undone by the node (BG1359: loadBalancing set by the audit, LM_MODIFICATION again 30 min later)
NODE_MANAGED = {"LM_MODIFICATION": {"loadBalancing"}, "MLB_MODIFICATION": {"loadBalancing"},
                "MRO_MODIFICATION": {"cellIndividualOffsetEUtran"}}


RELATION_TARGET = {"NRCellRelation": "nRCellRef", "EUtranCellRelation": "neighborCellRef",
                   "GUtranCellRelation": "neighborCellRef", "GeranCellRelation": "neighborCellRef"}


def _pair_relations(pre_mos, post_mos) -> list:
    """PRE relations without a POST relation of the same id -> the POST relation under the same parent pointing to the
    same cell (unique on both sides)"""
    def key(ldn, attrs):
        cls = classes_of(ldn)[-1]
        if cls not in RELATION_TARGET:
            return None
        target = text(attrs.get(RELATION_TARGET[cls], ""))
        return (ldn.rsplit(",", 1)[0], cls, target) if target else None

    by_pre, by_post = {}, {}
    for k, v in pre_mos.items():
        if k not in post_mos:
            g = key(k, v)
            if g:
                by_pre.setdefault(g, []).append(k)
    for k, v in post_mos.items():
        if k not in pre_mos:
            g = key(k, v)
            if g:
                by_post.setdefault(g, []).append(k)
    return [(a[0], by_post[g][0]) for g, a in by_pre.items() if len(a) == 1 and len(by_post.get(g, [])) == 1]


def _apply(mos, rules):
    return OrderedDict((_subst(k, rules), _subst(v, rules)) for k, v in mos.items()) if rules else mos


# NR resource blocks per channel bandwidth (MHz) at 30 kHz subcarrier spacing (band n78)
NR_RBS_30KHZ = {10: 24, 15: 38, 20: 51, 25: 65, 30: 78, 40: 106, 50: 133, 60: 162, 70: 189, 80: 217, 90: 245, 100: 273}


def _carrier_mhz(mos):
    """narrowest NRSectorCarrier bSChannelBwDL of a node in MHz (None without NR carriers)"""
    widths = {int(m.group(1)) for k, v in mos.items() if re.match(r"^GNBDUFunction=[^,]+,NRSectorCarrier=[^,]+$", k)
              for m in [re.match(r"^\s*(\d+)", text(v.get("bSChannelBwDL", "")))] if m}
    return min(widths) if widths else None


def _size_bwps(mos, a: int, b: int):
    """PRE carrier a MHz -> POST carrier b MHz: the PRE BWPs of the full carrier width take the POST cell's RB count
    and the width in their ids follows (BWP=Init_DL_40 -> Init_DL_60, BWPSet=40 -> BWPSet=60, references included);
    narrower BWPs stay as they are (RJ-NLCTG043-1 60 MHz B42 from RJ-NLFENC01-1 40 MHz: the 40 MHz BWPs fit but leave
    20 MHz unused, the cell's own 100 MHz ones are refused)"""
    out = OrderedDict()
    for k, v in mos.items():
        if re.match(r"^GNBDUFunction=[^,]+,BWP=[^,]+$", k) and text(v.get("numberOfRBs", "")) == str(NR_RBS_30KHZ[a]):
            v = OrderedDict(v)
            v["numberOfRBs"] = str(NR_RBS_30KHZ[b])
        out[k] = v
    return _apply(out, [(re.compile(rf"(?i)(BWP=\w*?)_{a}(?![0-9A-Za-z])"), rf"\g<1>_{b}"),
                        (re.compile(rf"(?i)(BWPSet=){a}(?![0-9A-Za-z])"), rf"\g<1>{b}")])


def _drop_bbu_links(mos, enbs: set, gnbs: set):
    """two PRE BBUs on one POST node: what one PRE BBU defines of the other (ExternalENodeBFunction /
    ExternalGNBCUCPFunction with the other BBU's eNBId / gNBId, their subtree, the relations pointing into them) are
    own cells on the POST node - left out, else the audit would create a neighbour definition of the node itself"""
    drop = [k for k, v in mos.items()
            if (classes_of(k)[-1] == "ExternalENodeBFunction" and text(v.get("eNBId", "")).lstrip("0") in enbs)
            or (classes_of(k)[-1] == "ExternalGNBCUCPFunction" and text(v.get("gNBId", "")).lstrip("0") in gnbs)]
    if not drop:
        return mos, 0
    under = tuple(d + "," for d in drop)
    drop = set(drop)

    def gone(k, v):
        if k in drop or k.startswith(under):
            return True
        ref = RELATION_TARGET.get(classes_of(k)[-1])
        t = text(v.get(ref, "")) if ref else ""
        return bool(t) and (t in drop or t.startswith(under))
    kept = OrderedDict((k, v) for k, v in mos.items() if not gone(k, v))
    return kept, len(mos) - len(kept)


def _merge_bbus(parts, nodes):
    """PRE BBUs moved onto one POST node -> one PRE: an MO both have gets the first BBU's values plus what only the
    other has; FeatureState ACTIVATED on any BBU stays ACTIVATED (the one node needs every feature either BBU used).
    -> (merged MOs, [(ldn, attr, taken node, taken value, other node, other value)])"""
    merged, origin, diffs = OrderedDict(), {}, []
    for node, mos in zip(nodes, parts):
        for k, v in mos.items():
            cur = merged.get(k)
            if cur is None:
                merged[k] = OrderedDict(v)
                origin[k] = node
                continue
            for a, x in v.items():
                if a not in cur:
                    cur[a] = x
                elif text(cur[a]) != text(x):
                    if a == "featureState" and "(ACTIVATED)" in text(x):
                        diffs.append((k, a, node, text(x), origin[k], text(cur[a])))
                        cur[a] = x
                    else:
                        diffs.append((k, a, origin[k], text(cur[a]), node, text(x)))
    return merged, diffs


def merged_pre(pres: list) -> KgetData:
    """one KgetData standing for several PRE BBUs (report / script headers): node names joined, MOs of all"""
    if len(pres) == 1:
        return pres[0]
    mos = OrderedDict()
    for p in pres:
        for k, v in p.mos.items():
            mos.setdefault(k, v)
    return KgetData(path=pres[0].path, node=" + ".join(p.node for p in pres), mos=mos, mom=pres[0].mom,
                    mom_from_log=pres[0].mom_from_log, preconditions=pres[0].preconditions,
                    release=", ".join(dict.fromkeys(p.release for p in pres if p.release)))


# ---------------------------------------------------------------------------------------------------- BBU pairing
def _cell_signature(data: KgetData) -> set:
    """(cell class, carrier, sector) of every cell - what a PRE and a POST BBU of the same layers have in common"""
    out = set()
    for k, v in data.mos.items():
        if CELL_CLASSES.match(k) and ",NRCellCU=" not in k:
            freq = text(v.get("earfcndl") or v.get("earfcn") or v.get("arfcnDL") or v.get("ssbFrequency") or "")
            sector = re.search(r"_([A-Za-z0-9])$", k)
            out.add((classes_of(k)[-1], freq, sector.group(1).upper() if sector else ""))
    return out


def _bbu_score(pre: KgetData, post: KgetData) -> int:
    if pre.node == post.node:
        return 10 ** 6
    a, b = _cell_signature(pre), _cell_signature(post)
    score = 10 * len(a & b) + len({x[:2] for x in a} & {x[:2] for x in b}) + len({x[0] for x in a} & {x[0] for x in b})
    pt, qt = site_token(pre.node), site_token(post.node)
    names = {k.replace(pt, qt) if pt and qt else k for k in pre.mos if CELL_CLASSES.match(k)}
    score += 3 * len(names & {k for k in post.mos if CELL_CLASSES.match(k)})
    if pre.node.rsplit("-", 1)[-1] == post.node.rsplit("-", 1)[-1]:     # KK-NLHSN013-1 / KK-NLHSN143-1
        score += 1
    return score


def pair_bbus(pres: list, posts: list) -> list:
    """-> [(POST node, [its PRE nodes])]: every POST BBU gets the PRE BBU with the same cells (layers, carriers,
    sectors; same node name wins), PRE BBUs left over join the POST BBU they fit best (2 PRE BBUs -> 1 POST BBU)"""
    if len(pres) < len(posts):
        raise ValueError(f"POST has {len(posts)} nodes ({', '.join(p.node for p in posts)}) but PRE only {len(pres)} "
                         f"({', '.join(p.node for p in pres)}) - upload the PRE kget of every BBU.")
    score = [[_bbu_score(p, q) for q in posts] for p in pres]
    best = max(itertools.permutations(range(len(pres)), len(posts)),
               key=lambda pick: sum(score[i][j] for j, i in enumerate(pick)))
    groups = [[pres[i]] for i in best]
    for i, p in enumerate(pres):
        if i not in best:
            groups[max(range(len(posts)), key=lambda j: score[i][j])].append(p)
    return [(q, sorted(g, key=lambda p: (p.node != q.node, -len(p.mos)))) for q, g in zip(posts, groups)]


def run_audit(pre, post: KgetData) -> AuditResult:
    """pre: the PRE KgetData, or a list of them (the PRE BBUs of this one POST node, the first one's values win)"""
    pres = [pre] if isinstance(pre, KgetData) else list(pre)
    cross = any(p.node != post.node for p in pres)
    rules, mapping = [], []
    for p in pres:
        if p.node != post.node:
            rules.append((re.compile(re.escape(p.node)), post.node))
            mapping.append((p.node, post.node))
    for p in pres:
        pt, qt = site_token(p.node), site_token(post.node)
        if len(pt) >= 4 and len(qt) >= 4 and pt != qt and (pt, qt) not in mapping:
            rules.append((re.compile(re.escape(pt)), qt))
            mapping.append((pt, qt))
    links, parts = 0, []
    for p in pres:
        mos = p.mos
        if len(pres) > 1:
            others = [_own_ids(o) for o in pres if o is not p]
            mos, n = _drop_bbu_links(mos, {e.lstrip("0") for e, g in others if e}, {g.lstrip("0") for e, g in others if g})
            links += n
        parts.append(_apply(mos, rules))
    view = OrderedDict((k, None) for mos in parts for k in mos)
    cell_renames = _pair_cells(view, post.mos, site_token(post.node))
    if cell_renames:
        # the cell name wherever it is a whole word: cell LDNs and ids made from it (UeCC=1,CgSwitch=<cell name>)
        names = sorted({(a.rsplit("=", 1)[1], b.rsplit("=", 1)[1]) for a, b in cell_renames}, key=lambda ab: -len(ab[0]))
        cell_rules = [(re.compile(rf"(?<![\w-]){re.escape(a)}(?![\w-])"), b) for a, b in names]
        parts = [_apply(mos, cell_rules) for mos in parts]
        mapping += [(a.rsplit(",", 1)[-1], b.rsplit(",", 1)[-1]) for a, b in cell_renames]
    if cross:
        # own eNBId / gNBId / cell numbers wherever they appear as a whole number: relation ids (40445-<id>-12,
        # auto404_45_2_<id>, auto<ECI>), struct members (pciDetectingCell enbId=<id>), plain values (eNodeBId);
        # several PRE BBUs: the numbers of every one of them, in all of them (a relation of one BBU to the other)
        qe, qg = _own_ids(post)
        post_cells = _own_cell_numbers(post.mos, qe)
        nums, ids = OrderedDict(), []
        for p, mos in zip(pres, parts):
            pe, pg = _own_ids(p)
            for k, a in _own_cell_numbers(mos, pe).items():
                b = post_cells.get(k)
                if b and a != b:
                    nums.setdefault(a, b)
            ids += [(a, b) for a, b in ((pe, qe), (pg, qg)) if a and b and a != b and len(a) >= 4]
        for a, b in ids:
            nums.setdefault(a, b)
        nums = sorted(nums.items(), key=lambda ab: -len(ab[0]))    # longest first: an ECI never loses digits to the eNBId rule
        if nums:
            num_rules = [_number_rule(a, b) for a, b in nums]
            parts = [_apply(mos, num_rules) for mos in parts]
            mapping += [ab for ab in nums if ab in ids]
            mapping.append((f"{sum(1 for ab in nums if ab not in ids)} own cell ECI/NCI", "POST values"))
        # BWPs follow the POST NR carrier (the carrier itself is site data, never corrected cross-site)
        qw = _carrier_mhz(post.mos)
        for i, mos in enumerate(parts):
            pw = _carrier_mhz(mos)
            if pw and qw and pw != qw and pw in NR_RBS_30KHZ and qw in NR_RBS_30KHZ:
                parts[i] = _size_bwps(mos, pw, qw)
                if (f"BWP {pw} MHz", f"{qw} MHz") not in [(x[0].split(' (')[0], x[1].split(' (')[0]) for x in mapping]:
                    mapping.append((f"BWP {pw} MHz ({NR_RBS_30KHZ[pw]} RBs)", f"{qw} MHz ({NR_RBS_30KHZ[qw]} RBs)"))
    named, diffs = _merge_bbus(parts, [p.node for p in pres]) if len(parts) > 1 else (parts[0], [])
    # an MO whose id differs only in case is the same profile (PRE PrefUeGroupSelectionProfile=QCI6 = POST qci6: the
    # node refuses a second one with the same prefUeGroupId/priority) - PRE takes the POST id, references included
    post_lower = {k.lower(): k for k in post.mos}
    renames = [(k, post_lower[k.lower()]) for k in named
               if k not in post.mos and k.lower() in post_lower and post_lower[k.lower()] not in named]
    if renames:
        rename_rules = [(re.compile(re.escape(a) + r"(?=,|$)"), b) for a, b in sorted(renames, key=lambda ab: -len(ab[0]))]
        named = OrderedDict((_subst(k, rename_rules), _subst(v, rename_rules)) for k, v in named.items())
        mapping += [(a.rsplit(",", 1)[-1], b.rsplit(",", 1)[-1]) for a, b in renames]
    # a relation to the same cell under another id is the same relation (PRE ANR 'auto<nCI>' = POST manual
    # '40445-<gNBId>-<cellLocalId>': the node refuses two relations with the same nRCellRef)
    rel_renames = _pair_relations(named, post.mos)
    if rel_renames:
        rel_rules = [(re.compile(re.escape(a) + r"(?=,|$)"), b) for a, b in sorted(rel_renames, key=lambda ab: -len(ab[0]))]
        named = OrderedDict((_subst(k, rel_rules), _subst(v, rel_rules)) for k, v in named.items())
        mapping.append((f"{len(rel_renames)} cell relations", "POST relation to the same cell"))
    pre_mos = OrderedDict(named)
    templates = _template_cells(pre_mos, post.mos)
    for cell, tpl, synth, differ in templates:
        pre_mos.update(synth)
    res = AuditResult(pre=merged_pre(pres), post=post, pre_mos=pre_mos, cross_site=cross, mapping=mapping,
                      template_cells=[(c, t, len(s), d) for c, t, s, d in templates], pres=pres,
                      bbu_links=links, bbu_diffs=diffs)
    enb, gnb = _own_ids(post)
    own = {x.lstrip("0") for x in [enb, gnb, *_own_cell_numbers(post.mos, enb).values()] if x}
    mom = post.mom

    def info_sheet(ldn, attr):
        for sheet, specs in INFO_SPECS.items():
            for mo_rx, attr_rx in specs:
                if _mo_match(mo_rx, ldn) and re.search(attr_rx, attr, re.I):
                    return sheet
        return ""

    for ldn in list(pre_mos) + [k for k in post.mos if k not in pre_mos]:
        if not ldn:
            continue
        section = section_of(ldn)
        a_pre, a_post = pre_mos.get(ldn), post.mos.get(ldn)
        if cross and section == CELL_REL and not _intra_site(ldn, a_pre or a_post, own):
            res.skipped_neighbours += 1
            continue
        if a_post is None:
            res.missing_mos.append(ldn)
            continue
        if a_pre is None:
            res.new_mos.append(ldn)
            continue
        lm = re.search(r"\((\w+)\)", text(a_post.get("lastModification", "")))
        managed = NODE_MANAGED.get(lm.group(1), set()) if lm and section == CELL_REL else set()
        for attr in list(a_pre) + [a for a in a_post if a not in a_pre]:
            if attr in managed and attr in a_pre and text(a_pre[attr]) != text(a_post.get(attr)):
                res.node_managed += 1
                continue
            sheet = info_sheet(ldn, attr)
            if not sheet and (_readonly(mom, ldn, attr) or _is_key(mom, ldn, attr)):
                continue
            if attr not in a_pre:
                continue                                   # new attribute of the POST software: not a finding
            vp, vq = a_pre[attr], a_post.get(attr)
            if isinstance(vp, dict) and (vq is None or isinstance(vq, dict)):
                for m, x in vp.items():
                    y = None if vq is None else vq.get(m)
                    res.items.append(Item(section, ldn, attr, m, text(x), "" if y is None else text(y),
                                          "Missing" if y is None else ("OK" if text(x) == text(y) else "NOT OK"), sheet))
                continue
            st = "Missing" if vq is None else ("OK" if text(vp) == text(vq) else "NOT OK")
            res.items.append(Item(section, ldn, attr, "", text(vp), "" if vq is None else text(vq), st, sheet))
    return res
