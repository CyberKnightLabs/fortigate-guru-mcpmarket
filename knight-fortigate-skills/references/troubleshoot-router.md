---
topic: "Troubleshooting router: every kind of FortiGate problem -> where it lives, what to read, which tools"
fortios: [7.6]
models: [all]
source: "skill references index (cheat sheets, troubleshooting-cheatsheet, admin-guide, cli) + MCP tool list"
verified: no
---

# Troubleshooting router

A FortiGate problem is not always "traffic does not pass". First classify the problem with the list below, then
follow `workflow-troubleshoot.md` with the entry for that class. Several classes can apply at once (an IPsec problem
that is really a routing problem, a slow network that is really conserve mode): rank them and check the cheapest first.

How to use an entry:
- **Where it lives**: a packet-flow stage (`packet-flow.md`) or a daemon / subsystem. If traffic is involved at all,
  also place it on the packet flow.
- **Read first**: MCP tools that only read (logs, monitor, `cmdb_get`, `diag_command`). No load on the device.
- **Debug**: the narrowest SSH tool, only if reading did not explain it (guardrails H).
- **Cheat sheets**: the user's own notes; search them first (`search_docs.py "<terms>" --book cheatsheet`).
  File names below are under `references/cheatsheet/user/` (FT = `Forti_Troubleshoot/`, FC = `fortigate_cheatsheet/`,
  MC = `m_cheatsheet_Fortigate_Cheatsheet/`). Then the books (`troubleshooting-cheatsheet`, `admin-guide`, `cli` diagnose).
- If a read-only command you need is not in the `diag_command` allowlist, say so, give the command for the user to run
  in their own SSH session, and mark it `[UNVERIFIED]` until checked against `cli`.

## 1. Traffic through the FortiGate
Symptoms: A cannot reach B, one-way traffic, wrong exit interface or tunnel, VIP not reachable, only some apps fail.
- Where: every packet-flow stage. Follow `playbooks/troubleshoot-by-packet-flow.md`.
- Read first: `log_traffic_forward`, `monitor_router_lookup`, `firewall_policy_list`, `diag_command "diagnose sys session list"`.
- Debug: `debug_flow` (src + dst + port), `packet_capture`.
- Cheat sheets: FT `Debug_Flow`, `packet_flow`, `Life_of_a_Packet_ingress`, `Session_Table`, `Session_Flags`,
  `deepdive_daignose_sys_session`, `FortiGate_Route_Lookup`, `FortiGate_Return_Packet_Routing`, `Packet_Sniffer`,
  `Dirty_Session`; FC `how_to_find_lack_of_nat_rule`, `central_nat_vs_VIP`, `type_of_RPF`,
  `when_source_and_destination_are_on_the_same_interface`.

## 2. Access to the FortiGate itself (GUI, SSH, API, ping to the interface)
Symptoms: cannot log in, GUI timeout, API 401/403, admin locked out, ping to the FortiGate fails.
- Where: packet-flow local-in stage (15), `httpsd` daemon. **Guardrails C first**: never test a fix on the only
  management path.
- Read first: `system_interface_get` (allowaccess), `system_admin_list` (trusthosts, no secrets), `log_traffic_local`,
  `log_event_system` (admin login events), `cmdb_list firewall/local-in-policy`.
- Debug: `debug_flow` on the admin source IP (look for `iprope_in_check() check failed`), `debug_application httpsd`.
- Cheat sheets: MC `FortiGate_Port443_and_Admin_Access`; FT `management_login_vs_data_plane_login`;
  FC `recovery`, `how_to_check_banned_IP_address`.

## 3. IPsec VPN
Symptoms: tunnel down, phase 1 or phase 2 fails, tunnel flaps, tunnel up but no traffic, one-way traffic in the tunnel.
- Where: IKE daemon for negotiation; packet-flow stages 5 (decrypt), 8 (route to the tunnel), 10 (policy), 18 (encrypt)
  for traffic.
- Read first: `monitor_vpn_ipsec`, `log_event_vpn`, `diag_command "diagnose vpn ike gateway list"`,
  `"diagnose vpn tunnel list"`, phase 1/2 config (`vpn_ipsec_phase1_get`, secrets come back redacted).
- Debug: `debug_ike` (one peer or tunnel); `packet_capture` for UDP 500/4500 or ESP; `debug_flow` for inner traffic.
- Cheat sheets: FT `ipsec_debug`, `troubleshoot_ipsec_vpn`, `IPsec_Connection_Steps`, `IKEv2_has_two_main_phases`,
  `What_Is_a_Child_SA`, `Packet_Capture_ipsec`, `IPsec_Hardware_Offloading`, `diagnose_ipsec_and_npu`,
  `what_is_anti_replay`; FC `ipsec_cheetsheet`, `ipsec_common_issues_resolution`, `Phase_1_deep_dive`,
  `ipsec_phase_2_deepdive`, `IPSEC_quick_mode_selector`, `IPSEC_route`, `DPD`, `NAT_vs_NAT_T`, `IPSEC_monitoring_cli_command`.

## 4. SSL VPN and remote access
Symptoms: cannot connect, disconnects, slow, portal issues, timeouts. (Check the model/version still supports SSL VPN;
see `sslvpn-to-ipsec-migration` and the release notes.)
- Where: `sslvpn` daemon, auth (class 7), then packet flow for the tunnel traffic.
- Read first: `monitor_vpn_ssl_list`, `vpn_ssl_settings_get`, `log_event_vpn`, `log_event_user`.
- Debug: `debug_application sslvpn` (and `fnbamd` for the login).
- Cheat sheets: FC `debug_and_diagnose_SSL_VPN`, `SSL_VPN_TIMEOUT`, `SSL_VPN_MODES`, `Session_Preservation_in_SSL_VPN`,
  `SSL_VPN_and_DOS_attack`; MC `FortiGate_IPsec_Remote_Access_2` (when moving to IPsec).

## 5. Routing and dynamic routing protocols
Symptoms: route missing, wrong route chosen, BGP/OSPF neighbor down or flapping, prefixes not received or advertised.
- Where: routing stage (8) and the routing daemons. Remember: sessions keep their route until cleared.
- Read first: `monitor_router_ipv4`, `monitor_router_lookup`, `diag_command "get router info routing-table all"`,
  `"get router info bgp summary"`, `"get router info ospf neighbor"`, `router_bgp_get`, `router_ospf_get`, `log_event_system`.
- Debug: `debug_bgp` (one `neighbor`, categories default `fsm` + `events`; `updates` for missing prefixes,
  `keepalives` for hold-timer drops) or `debug_ospf` (categories default `nfsm` + `events`; `ifsm` for DR/BDR, `lsa` /
  `route` for missing routes; `packet` is verbose; no per-neighbor filter exists). Run in the VDOM where the protocol runs.
- Cheat sheets: FT `Routing_Table_Database`, `What_is_BGP_and_RIB`, `BGP_STATES`, `BGP_ROUTE_SELECTION`,
  `BGP_ATTRIBUTE_CATEGORIES`, `BGP_Prefix_filtering`, `FortiGate_BGP_OPERATIONAL_COMMANDS`, `FortiGate_BGP_Realtime_Debug`,
  `BGP_EVENT_LOGGING`, `FortiGate_clear_bgp_session`, `FortiGate_OSPF_commands`, `OSPF_Neighbor_State_Progression`,
  `diagnose_ospf_authetication`, `ospf_log`, `ospf_prefix`, `ip_protocol_89`; FC `routes`, `RPF_config`;
  MC `FortiGate_Policy_Routing_Final`.

## 6. SD-WAN
Symptoms: wrong member used, no failover, SLA always failing, app steering not working, flapping between links.
- Where: routing stage (8) with SD-WAN rules and health checks; app steering needs Application Control / ISDB.
- Read first: `monitor_sdwan_health_check`, `monitor_sdwan_members`, `router_sdwan_get`,
  `diag_command "diagnose sys sdwan service"` / `"diagnose sys sdwan health-check"`, `log_event_system`.
- Debug: `debug_flow` on one flow (shows the chosen route); `packet_capture` on the health-check target.
- Cheat sheets: FC `sdwan_cheatsheet`, `sdwan_architect`, `Fortinet_SDwan_arch_and_component`, `What_Is_SDWAN`;
  FT `snat_and_routing`, `Session_Based_Forwarding`. Books: `sdwan-*`.

## 7. High availability (HA)
Symptoms: cluster out of sync, unexpected failover, split brain, secondary not taking over, heartbeat problems.
- Where: HA daemons and heartbeat links; session sync for traffic after failover.
- Read first: `system_ha_status`, `diag_command "get system ha status"`, `"diagnose sys ha checksum cluster"` (read-only; `recalculate` is not allowed),
  `log_event_system` (HA events).
- Debug: `debug_ha` with module `hatalk` (heartbeat, election, failover) or `hasync` (config / session sync);
  refused on a standalone unit. Never trigger a failover to test it (a failover is a change).
- Cheat sheets: FT `analzye_ha`; FC `Failover_Logic_in_FortiGate_HA`, `Primary_Election_Logic`, `primary_vs_secondary`,
  `ha_monitoring_cli_gui`, `data_sync_over_ha`, `Synchronization_Types`, `trigger_failover`, `failover_with_gui`,
  `Can_Heartbeat_and_Monitored_Interfaces_Be_the_Same`, `Ha_defintion`.

## 8. Performance: CPU, memory, conserve mode, slowness
Symptoms: high CPU, high memory, conserve mode, everything slow, sessions dropped under load, GUI slow.
- Where: system level (processes, IPS engine, wad, NP offload missing), not a packet-flow stage. Check offload: a
  session that should be on the NP but runs on the CPU raises CPU.
- Read first: `cpu_usage`, `system_performance_status`, `system_resource_usage`, `monitor_system_process_list`,
  `diag_command "diagnose sys top-summary"`, `"diagnose sys mpstat"`, `"diagnose sys session stat"`, `log_event_system`.
- Debug: none by default. **Do not start debugs at high CPU** (guardrails H); explain the CPU warning.
- Cheat sheets: FT `FortiGate_CPU_Usage`, `What_Is_Conserve_Mode`, `Conserve_Mode_and_anti_virus`, `sys_top`,
  `FortiGate_Slabs`, `memory_check_vdom`, `IPS_Engine_and_CPU`, `NMI_watchdog`, `FortiGate_Health_Check`;
  FC `cpu_monitor`, `performance_check`, `memory_conserve_mode`, `What_is_conserve_mode`, `Check_memory_top`, `ips_fail_safe`.
  Books: `hardware-acceleration`, `parallel-path-processing`.

## 9. Interfaces, hardware and offload
Symptoms: link down or flapping, errors/drops on a port, duplex or speed mismatch, LLDP neighbor missing, NP offload
not happening, disk errors.
- Where: ingress/egress stages (1, 20), NP processors, hardware.
- Read first: `monitor_interface_stats`, `system_interface_list`, `monitor_network_lldp_neighbors`,
  `diag_command "get hardware nic <port>"`, `"diagnose hardware deviceinfo nic <port>"`, `"diagnose netlink interface list"`.
- Debug: `packet_capture` on the port.
- Cheat sheets: FT `Debug_Flow_Hardware_Acceleration`, `how_to_see_mac_address_table_and_arp`; FC `internal_hardwre_interface`,
  `Check_LLDP_neighbors`, `lldp_config`, `Advanced_Network_Settings`, `displays_all_mounted_file_systems`;
  MC `FortiGate_NPU_Hardware_Acceleration_1`, `FortiGate_NPU_Technical_Guide`, `EMAC_VLAN_Examples_final`.

## 10. Authentication and user identity
Symptoms: LDAP/RADIUS/TACACS+ login fails, FortiToken fails, SAML fails, FSSO users not seen, captive portal loops,
users matched to the wrong group.
- Where: packet-flow stages 6 (captive portal) and 13 (auth after policy lookup); daemons `fnbamd`, `authd`, `fssod`.
- Read first: `log_event_user`, `monitor_user_firewall`, `user_ldap_list`, `user_radius_list`, `user_saml_list`,
  `diag_command "diagnose test authserver ..."` (needs a test user: the user types the password, never Claude).
- Debug: `debug_application fnbamd` / `authd` / `fssod`.
- Cheat sheets: FT `debug_authetication`, `fortinet_authetication_debug_command`, `LDAP_Authentication_Test`,
  `FortiGate_RADIUS_Authentication_Test`, `FortiGate_RADIUS_sniff`, `sniff_ldap_traffic_with_error_code`,
  `Find_the_Base_DN_from_Active_Directory_for_LDAP_Regular_Bind`, `map_dsquery_with_ldap_menu`, `SAML`,
  `FortiGate_SAML_Troubleshooting`, `FortiGate_as_SAML_SP_and_as_SAML_IdP`, `Fortinet_FSSO_Troubleshooting_Checklist`,
  `what_is_Fortinet_FSSO`, `Monitoring_Authenticated_Users`; FC `FSSO_in_FortiGate`, `FSSO_user_verification`,
  `FSSP_cli_commands`, `where_to_check_fsso_logs`, `where_to_check_user_login_off_logs`, `verify_between_fortigate_and_agent_collector`;
  MC `FSSO_Final`, `FortiGate_Captive_Portal_Final`, `Device_Detection_Final`.

## 11. Security profiles and SSL inspection
Symptoms: site blocked or not blocked, certificate errors, an app breaks with deep inspection, false positive IPS, AV
blocks a file, downloads slow, HSTS errors.
- Where: UTM stage (16): flow engine (IPS) or proxy (wad); Policy mode security policy; SSL decryption.
- Read first: the matching UTM log (`log_webfilter`, `log_ips_attack`, `log_app_ctrl`, `log_virus`, `log_dns`) with
  the profile and policy ID; `firewall_ssl_ssh_profile_list`, the profile (`webfilter_profile_get`, `ips_sensor_get`, ...).
- Debug: `debug_application wad` (proxy mode, where the model has it), `debug_application dnsproxy` (DNS filter);
  `debug_flow` to confirm which policy and profile.
- Cheat sheets: FT `SSL_Inspection_Modes`, `SSL_and_HSTS`, `How_IPS_Identifies_Protocols`, `FortiGate_IPS_Engine_helper_vs_engine`,
  `Antivirus_Order_of_Operations`, `AV_standard_vs_extreme`, `Protocol_Options_advance`, `How_to_Investigate_an_Infection`;
  FC `https_inspection_order`, `ssl_inpection_rule`, `SSL_decryption_methods`, `ssl_debug_commands`, `Server_Certificate_SNI_Check`,
  `Blocked_certificates`, `HSTS`, `ECH_TLS_Control`, `QUICK_DOH`, `anydesk_with_full_ssl_inspection`, `proxy_http_s_traffic_issue`,
  `flow_base_and_tcp_reset`, `Web_filter_types`, `Static_URL_Filter`, `web_filter_exempt_url_from_a_category_block`,
  `FortiGuard_Category_Filtering`, `Proxy_base_AV`, `AV_protocol_option`, `streambase`, `rate_base_signature`.

## 12. FortiGuard, updates, licensing, rating
Symptoms: signatures not updating, web filter rating errors, license shown invalid, FortiGuard unreachable.
- Where: `update` and `forticldd` daemons; rating servers; DNS and routing for the FortiGate's own traffic (local-out).
- Read first: `system_fortiguard_status`, `monitor_license_status`, `diag_command "diagnose autoupdate versions"`,
  `log_event_system`.
- Debug: `debug_application update` / `forticldd`.
- Cheat sheets: FT `FortiGuard_Troubleshooting_Cheat_Sheet`, `FortiGuard_Common_Issues`, `FortiGuard_Troubleshooting_Tips`,
  `FortiGuard_Update_Status`, `FortiGuard_Web_Filtering_troubleshoot`, `debugFortiGuard_Web_Filtering`, `debug_fortiguard_service`,
  `diagnose_debug_rating`, `fortiguard_server_selection`, `FortiGuard_pull_vs_persistent`, `FortiGuard_communcation_vdom`,
  `FortiGuard_AV_IPS_using_web_proxy`, `IPS_signature_cant_get_downloaded`, `force_an_update`; FC `update_definitions`.

## 13. Security Fabric, FortiManager, FortiAnalyzer and logging
Symptoms: device not joining the Fabric, FortiManager shows the device down or out of sync, logs not reaching
FortiAnalyzer or syslog, missing logs.
- Where: `csfd` (Fabric), `fgfmd` (FortiManager), log daemons; the FortiGate's own outgoing traffic.
- Read first: `log_fortianalyzer_setting_get`, `log_syslogd_get`, `log_disk_setting_get`, `log_event_system`.
- Debug: `debug_application csfd` / `fgfmd`.
- Cheat sheets: FT `Security_Fabric_troubleshoot`, `Troubleshoot_security_Fabric`, `Security_Fabric_Communication`,
  `troubleshooting_downstream`, `forti_telemetry`; FC `debug_fgfm`, `debug_adding_to_fortimanager`, `debug_for_adding_device`,
  `Debug_tunnel_between_fortigate_and_fortimanger`, `commands_for_troubleshoot_fgm`, `fmg_keepalive`, `FMG_to_FGT_NAT`,
  `Logging_appreance_at_session_begin_or_end_of_session`.

## 14. DHCP, DNS and NTP
Symptoms: clients get no address, wrong DNS answers, DNS filter not applied, time wrong (breaks certificates, FSSO, logs).
- Where: `dhcps` / `dhcpc` / `dnsproxy` daemons; local-in (stage 15) for DNS to the FortiGate.
- Read first: `system_dhcp_server_list`, `monitor_interface_dhcp_status`, `system_dns_get`, `system_ntp_get`,
  `system_time_get`, `log_dns`.
- Debug: `debug_application dhcps` / `dhcpc` / `dnsproxy`; `packet_capture` for UDP 67/68, 53, 123.
- Cheat sheets: MC `fortigate_ntp_cheatsheet`, `ntp_txt`.

## 15. Wireless and FortiSwitch (managed by the FortiGate)
Symptoms: AP offline, clients cannot join an SSID, poor wireless, switch not authorized, port issues on a managed switch.
- Where: wireless and switch controllers; then the packet flow for client traffic.
- Read first: `monitor_wifi_managed_ap`, `monitor_wifi_ap_status`, `monitor_wifi_client_list`, `wifi_vap_list`,
  `monitor_switch_controller_managed_switch`, `monitor_switch_controller_port_stats`.
- Debug: no dedicated MCP debug; give filtered commands from the docs.
- Sources: `admin-guide` (wireless, switch controller sections); FC `Show_device_list`.

## 16. System stability, upgrade and configuration
Symptoms: reboot or crash, process stuck, upgrade failed, config not saved / failed reload, feature missing after upgrade.
- Where: system level; known bugs.
- Read first: `device_info`, `system_firmware_list`, `log_event_system` (crash, reboot), `system_status`;
  release notes known issues for the exact version (`--book release-notes --version <version>`).
- Cheat sheets: FC `what_is_Failed_Reload`, `Detect_a_Stuck_Task`, `Database_Integrity_Commands`, `recovery`, `how_to_shutdown`,
  `import_failed`; FT `NMI_watchdog`, `Automation_Stitches`. Books: `firmware-upgrade`, `release-notes`.

## When nothing fits
Use the general workflow, form hypotheses, and search the cheat sheets and `troubleshooting-cheatsheet` by symptom words.
If traffic is involved at any point, still walk the packet flow.
