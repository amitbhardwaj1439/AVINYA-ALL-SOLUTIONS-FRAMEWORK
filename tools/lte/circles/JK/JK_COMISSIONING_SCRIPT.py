"""JK (Jammu & Kashmir) commissioning templates: 01 SiteBasic per BBU, the ABIS session of a 2G/4G site and the ENM
profiles - laid out as on the JK kgets of 2026-11-30 (Downloads\\JK_Kget: TDRM710 5216, FBHR781 5216+R503, FDRM710 /
FSRI347 6630, FVIJ781 6631, JK-NLVIJ781-1 / JK-NLSRI347-1 / JK-NLJMR651-1 6651).

JK transport (all nodes, IPv6 OAM): one Router=LTEUP, one InterfaceIPv6=NR on VlanPort={tnPortId}_UP (2G/4G sites:
on Bridge=PIU over {tnPortId}_UP + {Bridge_tnPortId}_UP + {PIU_tnPortId}_PIU, added by views.circle_site_basic_bridge)
carrying
  AddressIPv6=LTE  OAM + S1 + TWAMP              (RF OAM_IP / OAM_GW, primary, NextHop=LTE adminDistance 1)
  AddressIPv6=X2   X2 / ENDC of the eNodeB       (RF Anchor_ENDC_IP on a 4G only node, NR_ENDC_IP on a 4G/5G node)
  AddressIPv6=NR   gNodeB (4G/5G node)           (RF NR_IP)
  RouteTableIPv6Static=1,Dst=default ::/0: NextHop=LTE (OAM_GW, 1) + NextHop=1 (X2 subnet GW, adminDistance 2)
Abis (2G/4G): Router=ABIS, VlanPort / InterfaceIPv4 / AddressIPv4 {tnPortId}_ABIS, RouteTableIPv4Static=5,Dst=BSC.
5216+R503: the R503 (FieldReplaceableUnit=R503, RiPorts, RiLinks R5_1..R5_3 from baseband RiPort A / B / C) is in
the SiteBasic, so the SiteEquipment radios on R503 ports find it.

Placeholders (views JK block, jk_site_basic_values): eNodeBName, fingerprint, fieldReplaceableUnitId, tnPortId,
OAM_vlan, OAM_IP, OAM_GW, dnPrefix, enm_snmp, enm_ntp, dns_dscp.
The SiteBasic makes only what the commissioning needs (OAM / S1 address LTE + its route). AddressIPv6=X2 + NextHop=1
come with the ENDC anchor: a 4G only node in its 02 Cell_Def (views.jk_anchor_4g_only_amos), a 4G/5G node in NR 01
together with AddressIPv6=NR and Router=Node_Internal_F1.
"""

# ENM of the JK nodes: RF column ENM = ENM1..ENM4 = the JK ENMs jkhr..enm1..4 (user 2026-12-01; the kget shows the ENM
# in its enrollment OU, e.g. enrollmentAuthorityName ...,OU=jkhrenm3). Per ENM: SNMP trap target (SnmpTargetV2C=ENMFM),
# NTP server, dnPrefix of a 4G node (5G nodes: SubNetwork=ONRM_ROOT_MO,SubNetwork=LTE_5G).
#   ENM2 = jkhpenm2: FSRI347 / FVIJ781 / JK-NLSRI347-1 / JK-NLVIJ781-1 kgets
#   ENM3 = jkhrenm3: TDRM710 / FBHR781 / FDRM710 / JK-NLJMR651-1 kgets
#   ENM1 / ENM4: no kget yet - views uses JK_ENM_DEFAULT with a warning
JK_ENM_PROFILES = {
    "2": {"snmp": "2401:4900:24:c00::7a7", "ntp": "2401:4900:24:c00::75a",
          "dn_lte": "SubNetwork=ONRM_ROOT_MO,SubNetwork=LTE", "dns_dscp": 40},
    "3": {"snmp": "2401:4900:24:c00::a9f", "ntp": "2401:4900:24:c00::a52",
          "dn_lte": "SubNetwork=ONRM_ROOT_MO,SubNetwork=LTE,SubNetwork=Baseband", "dns_dscp": 28},
}
JK_ENM_DEFAULT = "3"
JK_DN_PREFIX_5G = "SubNetwork=ONRM_ROOT_MO,SubNetwork=LTE_5G"
JK_DNS_SERVERS = ("10.3.41.116", "10.3.41.117")

_HELLO = """<?xml version="1.0" encoding="UTF-8"?>
<hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <capabilities>
    <capability>urn:ietf:params:netconf:base:1.0</capability>
  </capabilities>
</hello>
]]>]]>
"""
_CLOSE = """<rpc message-id="Closing" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <close-session></close-session>
</rpc>
]]>]]>
"""

# R503 of a 5216+R503 (FBHR781 kget): RiPorts 1-7, 9-16, RiLink R5_n = baseband RiPort A / B / C -> R503 RiPort n.
# The baseband RiPorts A-C are made here too (merge; the SiteEquipment 5216 block makes them again).
_R503_RI_PORTS = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16]
_R503 = "\n".join([
    '        <Equipment xmlns="urn:com:ericsson:ecim:ReqEquipment">',
    "          <equipmentId>1</equipmentId>",
    '          <FieldReplaceableUnit xmlns="urn:com:ericsson:ecim:ReqFieldReplaceableUnit">',
    "            <fieldReplaceableUnitId>{fieldReplaceableUnitId}</fieldReplaceableUnitId>"]
    + [f'            <RiPort xmlns="urn:com:ericsson:ecim:ReqRiPort">\n              <riPortId>{p}</riPortId>\n'
       "              <administrativeState>UNLOCKED</administrativeState>\n            </RiPort>" for p in "ABC"]
    + ["          </FieldReplaceableUnit>",
       '          <FieldReplaceableUnit xmlns="urn:com:ericsson:ecim:ReqFieldReplaceableUnit">',
       "            <fieldReplaceableUnitId>R503</fieldReplaceableUnitId>",
       "            <administrativeState>UNLOCKED</administrativeState>",
       "            <isSharedWithExternalMe>false</isSharedWithExternalMe>"]
    + [f'            <RiPort xmlns="urn:com:ericsson:ecim:ReqRiPort">\n              <riPortId>{p}</riPortId>\n'
       "              <administrativeState>UNLOCKED</administrativeState>\n            </RiPort>" for p in _R503_RI_PORTS]
    + ["          </FieldReplaceableUnit>"]
    + [f'          <RiLink xmlns="urn:com:ericsson:ecim:ReqRiLink">\n            <riLinkId>R5_{n}</riLinkId>\n'
       f"            <riPortRef1>ManagedElement=1,Equipment=1,FieldReplaceableUnit={{fieldReplaceableUnitId}},RiPort={p}</riPortRef1>\n"
       f"            <riPortRef2>ManagedElement=1,Equipment=1,FieldReplaceableUnit=R503,RiPort={n}</riPortRef2>\n"
       "          </RiLink>" for n, p in ((1, "A"), (2, "B"), (3, "C"))]
    + ["        </Equipment>"]) + "\n"

def _site_basic(extra=""):
    """JK 01 SiteBasic (IPv6 OAM) with BBU specific MOs ``extra`` at the end of transaction 1"""
    dns = "".join(f"\n              <serverAddress>{a}</serverAddress>" for a in JK_DNS_SERVERS)
    return _HELLO + """<rpc message-id="1" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target>
      <running />
    </target>
    <config xmlns:xc="urn:ietf:params:xml:ns:netconf:base:1.0">
      <ManagedElement xmlns="urn:com:ericsson:ecim:ComTop">
        <managedElementId>1</managedElementId>
        <dnPrefix>{dnPrefix},MeContext={eNodeBName}</dnPrefix>
        <SystemFunctions>
          <systemFunctionsId>1</systemFunctionsId>
          <Lm xmlns="urn:com:ericsson:ecim:RcsLM">
            <lmId>1</lmId>
            <fingerprint>{fingerprint}</fingerprint>
          </Lm>
          <SecM xmlns="urn:com:ericsson:ecim:RcsSecM">
            <secMId>1</secMId>
            <UserManagement>
              <userManagementId>1</userManagementId>
              <LdapAuthenticationMethod xmlns="urn:com:ericsson:ecim:RcsLdapAuthentication">
                <ldapAuthenticationMethodId>1</ldapAuthenticationMethodId>
                <administrativeState>UNLOCKED</administrativeState>
              </LdapAuthenticationMethod>
              <UserIdentity xmlns="urn:com:ericsson:ecim:RcsUser">
                <userIdentityId>1</userIdentityId>
                <MaintenanceUser>
                  <maintenanceUserId>1</maintenanceUserId>
                  <userName>rbs</userName>
                  <password>
                    <cleartext />
                    <password>rbs</password>
                  </password>
                </MaintenanceUser>
              </UserIdentity>
            </UserManagement>
          </SecM>
          <SysM xmlns="urn:com:ericsson:ecim:RcsSysM">
            <sysMId>1</sysMId>
            <CliTls>
              <cliTlsId>1</cliTlsId>
              <administrativeState>UNLOCKED</administrativeState>
            </CliTls>
          </SysM>
        </SystemFunctions>
        <Transport>
          <transportId>1</transportId>
          <Router xmlns="urn:com:ericsson:ecim:RtnL3Router">
            <routerId>LTEUP</routerId>
            <hopLimit>64</hopLimit>
            <pathMtuExpiresIPv6>86400</pathMtuExpiresIPv6>
            <ttl>64</ttl>
          </Router>
        </Transport>
        <Equipment xmlns="urn:com:ericsson:ecim:ReqEquipment">
          <equipmentId>1</equipmentId>
          <FieldReplaceableUnit xmlns="urn:com:ericsson:ecim:ReqFieldReplaceableUnit">
            <fieldReplaceableUnitId>{fieldReplaceableUnitId}</fieldReplaceableUnitId>
            <TnPort xmlns="urn:com:ericsson:ecim:ReqTnPort">
              <tnPortId>{tnPortId}</tnPortId>
            </TnPort>
          </FieldReplaceableUnit>
        </Equipment>
        <Transport>
          <transportId>1</transportId>
          <EthernetPort xmlns="urn:com:ericsson:ecim:RtnL2EthernetPort">
            <ethernetPortId>{tnPortId}</ethernetPortId>
            <administrativeState>UNLOCKED</administrativeState>
            <admOperatingMode>1G_FULL</admOperatingMode>
            <autoNegEnable>true</autoNegEnable>
            <encapsulation>ManagedElement=1,Equipment=1,FieldReplaceableUnit={fieldReplaceableUnitId},TnPort={tnPortId}</encapsulation>
          </EthernetPort>
          <VlanPort xmlns="urn:com:ericsson:ecim:RtnL2VlanPort">
            <vlanPortId>{tnPortId}_UP</vlanPortId>
            <encapsulation>ManagedElement=1,Transport=1,EthernetPort={tnPortId}</encapsulation>
            <isTagged>true</isTagged>
            <vlanId>{OAM_vlan}</vlanId>
          </VlanPort>
          <Router xmlns="urn:com:ericsson:ecim:RtnL3Router">
            <routerId>LTEUP</routerId>
            <InterfaceIPv6 xmlns="urn:com:ericsson:ecim:RtnL3InterfaceIPv6">
              <interfaceIPv6Id>NR</interfaceIPv6Id>
              <encapsulation>ManagedElement=1,Transport=1,VlanPort={tnPortId}_UP</encapsulation>
              <dscpNdp>48</dscpNdp>
              <mtu>1500</mtu>
              <AddressIPv6>
                <addressIPv6Id>LTE</addressIPv6Id>
                <address>{OAM_IP}</address>
                <primaryAddress>true</primaryAddress>
              </AddressIPv6>
            </InterfaceIPv6>
          </Router>
        </Transport>
        <SystemFunctions>
          <systemFunctionsId>1</systemFunctionsId>
          <SysM xmlns="urn:com:ericsson:ecim:RcsSysM">
            <sysMId>1</sysMId>
            <OamAccessPoint>
              <oamAccessPointId>1</oamAccessPointId>
              <accessPoint>ManagedElement=1,Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=LTE</accessPoint>
            </OamAccessPoint>
            <OamTrafficClass>
              <oamTrafficClassId>1</oamTrafficClassId>
              <dscp>28</dscp>
            </OamTrafficClass>
            <Snmp xmlns="urn:com:ericsson:ecim:RcsSnmp">
              <snmpId>1</snmpId>
              <administrativeState>UNLOCKED</administrativeState>
              <agentAddress>
                <host>0.0.0.0</host>
                <port>161</port>
              </agentAddress>
              <SnmpTargetV2C>
                <snmpTargetV2CId>ENMFM</snmpTargetV2CId>
                <community>enm-public</community>
                <address>{enm_snmp}</address>
                <port>162</port>
                <administrativeState>UNLOCKED</administrativeState>
              </SnmpTargetV2C>
            </Snmp>
            <TimeM xmlns="urn:com:ericsson:ecim:RcsTimeM">
              <timeMId>1</timeMId>
              <Ntp>
                <ntpId>1</ntpId>
                <NtpServer>
                  <ntpServerId>1</ntpServerId>
                  <serverAddress>{enm_ntp}</serverAddress>
                  <administrativeState>UNLOCKED</administrativeState>
                </NtpServer>
              </Ntp>
            </TimeM>
          </SysM>
        </SystemFunctions>
        <Transport>
          <transportId>1</transportId>
          <Router xmlns="urn:com:ericsson:ecim:RtnL3Router">
            <routerId>LTEUP</routerId>
            <DnsClient xmlns="urn:com:ericsson:ecim:RtnDnsClient">
              <dnsClientId>1</dnsClientId>
              <dscp>{dns_dscp}</dscp>""" + dns + """
            </DnsClient>
            <RouteTableIPv6Static xmlns="urn:com:ericsson:ecim:RtnRoutesStaticRouteIPv6">
              <routeTableIPv6StaticId>1</routeTableIPv6StaticId>
              <Dst>
                <dstId>default</dstId>
                <dst>::/0</dst>
                <NextHop>
                  <nextHopId>LTE</nextHopId>
                  <address>{OAM_GW}</address>
                  <adminDistance>1</adminDistance>
                  <bfdMonitoring>true</bfdMonitoring>
                </NextHop>
              </Dst>
            </RouteTableIPv6Static>
          </Router>
        </Transport>
""" + extra + """      </ManagedElement>
    </config>
  </edit-config>
</rpc>
]]>]]>
""" + _CLOSE + _HELLO + """<rpc message-id="2" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target>
      <running />
    </target>
    <config xmlns:xc="urn:ietf:params:xml:ns:netconf:base:1.0">
      <ManagedElement xmlns="urn:com:ericsson:ecim:ComTop">
        <managedElementId>1</managedElementId>
        <networkManagedElementId>{eNodeBName}</networkManagedElementId>
      </ManagedElement>
    </config>
  </edit-config>
</rpc>
]]>]]>
""" + _CLOSE


# per BBU (views bbu_script_mapping): 6651 / 6655 with the NR internal F1, 5216+R503 with the R503, the others plain
JK_SiteBasic_ipv6_6651 = _site_basic()      # Node_Internal_F1 + NR / X2 addresses: NR 01 (as the JK 6651 kgets)
JK_SiteBasic_ipv6_6631 = _site_basic()
JK_SiteBasic_ipv6_6630 = _site_basic()
JK_SiteBasic_ipv6_6339 = _site_basic()
JK_SiteBasic_ipv6_6303 = _site_basic()
JK_SiteBasic_5216_IPV6 = _site_basic()
JK_SiteBasic_ipv6_5216_R503 = _site_basic(_R503)

# IPv4 OAM: no JK node has it (all JK kgets IPv6) and the JK ENM IPv4 addresses are unknown - views prints a warning
# and writes no SiteBasic for an IPv4 OAM JK row. The names stay for the views imports.
JK_SiteBasic_ipv4_6651 = JK_SiteBasic_ipv4_6631 = JK_SiteBasic_ipv4_6630 = JK_SiteBasic_ipv4_6353 = None
JK_SiteBasic_ipv4_6339 = JK_SiteBasic_ipv4_6303 = JK_SiteBasic_5216_IPV4 = None

# 2G/4G site: Abis transport (FDRM710 / FSRI347 / FVIJ781 / FBHR781 kgets), its own session after the SiteBasic
JK_ABIS_Site_Basic_script = _HELLO + """<rpc message-id="ABIS" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target>
      <running />
    </target>
    <config xmlns:xc="urn:ietf:params:xml:ns:netconf:base:1.0">
      <ManagedElement xmlns="urn:com:ericsson:ecim:ComTop">
        <managedElementId>1</managedElementId>
        <Transport>
          <transportId>1</transportId>
          <VlanPort xmlns="urn:com:ericsson:ecim:RtnL2VlanPort">
            <vlanPortId>{tnPortId}_ABIS</vlanPortId>
            <encapsulation>ManagedElement=1,Transport=1,EthernetPort={tnPortId}</encapsulation>
            <isTagged>true</isTagged>
            <userLabel>ABIS</userLabel>
            <vlanId>{ABIS_vlan}</vlanId>
          </VlanPort>
          <Router xmlns="urn:com:ericsson:ecim:RtnL3Router">
            <routerId>ABIS</routerId>
            <InterfaceIPv4 xmlns="urn:com:ericsson:ecim:RtnL3InterfaceIPv4">
              <interfaceIPv4Id>{tnPortId}_ABIS</interfaceIPv4Id>
              <encapsulation>ManagedElement=1,Transport=1,VlanPort={tnPortId}_ABIS</encapsulation>
              <mtu>1500</mtu>
              <pcpArp>6</pcpArp>
              <userLabel>ABIS</userLabel>
              <AddressIPv4>
                <addressIPv4Id>{tnPortId}_ABIS</addressIPv4Id>
                <address>{ABIS_IP}</address>
              </AddressIPv4>
            </InterfaceIPv4>
            <RouteTableIPv4Static xmlns="urn:com:ericsson:ecim:RtnRoutesStaticRouteIPv4">
              <routeTableIPv4StaticId>5</routeTableIPv4StaticId>
              <Dst>
                <dstId>BSC</dstId>
                <dst>0.0.0.0/0</dst>
                <NextHop>
                  <nextHopId>5</nextHopId>
                  <address>{ABIS_GW}</address>
                  <adminDistance>1</adminDistance>
                  <bfdMonitoring>true</bfdMonitoring>
                </NextHop>
              </Dst>
            </RouteTableIPv4Static>
          </Router>
        </Transport>
      </ManagedElement>
    </config>
  </edit-config>
</rpc>
]]>]]>
""" + _CLOSE

