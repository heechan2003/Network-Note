---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_conn_ikevpn/command/sec-cr-book.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_conn_vpnips/command/sec-cr-book.html
---

# IPsec (Cisco IOS)
Cisco IOS commands for [[Cybersecurity/Privacy and Secure Access/IPsec|IPsec]] VPNs.

## Verification
```text
# show crypto isakmp sa
# show crypto ikev2 sa
# show crypto ipsec sa
# show crypto ipsec transform-set
# show crypto map
# show crypto session
```

## IKEv1 Policy (ISAKMP)
```text
(config)# crypto isakmp policy <priority>
(config-isakmp)# encryption {des | 3des | aes | aes 192 | aes 256}
(config-isakmp)# hash {md5 | sha}
(config-isakmp)# authentication {pre-share | rsa-sig | rsa-encr}
(config-isakmp)# group {1 | 2 | 5 | 14 | 19 | 20 | 24}
(config-isakmp)# lifetime <seconds>
```
Lower priority values are preferred

### Pre-Shared Keys
```text
(config)# crypto isakmp key <key> address <peer-address>
```

```text
(config)# crypto keyring <keyring-name>
(config-keyring)# pre-shared-key address <peer-address> key <key>
```
named keyring supports per-VRF or per-peer keys instead of one global pre-shared key

## IKEv2
```text
(config)# crypto ikev2 proposal <proposal-name>
(config-ikev2-proposal)# encryption <algorithm>
(config-ikev2-proposal)# integrity <algorithm>
(config-ikev2-proposal)# group <dh-group>
```

```text
(config)# crypto ikev2 policy <policy-name>
(config-ikev2-policy)# proposal <proposal-name>
```

```text
(config)# crypto ikev2 keyring <keyring-name>
(config-ikev2-keyring)# peer <peer-name>
(config-ikev2-keyring-peer)# address <peer-address>
(config-ikev2-keyring-peer)# pre-shared-key <key>
```

```text
(config)# crypto ikev2 profile <profile-name>
(config-ikev2-profile)# match identity remote address <peer-address>
(config-ikev2-profile)# authentication remote pre-share
(config-ikev2-profile)# authentication local pre-share
(config-ikev2-profile)# keyring local <keyring-name>
```

## Transform Sets
IKE SA / Transforms specify the AH/ESP protocol and algorithm
```text
(config)# crypto ipsec transform-set <transform-set-name> <transform1> [<transform2>] [<transform3>]
(cfg-crypto-trans)# mode {tunnel | transport}
```

AH: `ah-md5-hmac`, `ah-sha-hmac`, `ah-sha256-hmac`
ESP encryption: `esp-des`, `esp-3des`, `esp-aes`, `esp-aes 192`, `esp-aes 256`, `esp-gcm`, `esp-null`
ESP authentication: `esp-md5-hmac`, `esp-sha-hmac`, `esp-sha256-hmac`, `esp-sha384-hmac`, `esp-sha512-hmac`

## Encryption Domain
```text
(config)# access-list <acl-number> permit ip <source> <source-wildcard> <destination> <destination-wildcard>
```
Defines the traffic a policy-based (crypto map) IPsec SA protects

## Policy-Based VPN (Crypto Map)
```text
(config)# crypto map <map-name> <sequence-number> ipsec-isakmp
(config-crypto-map)# set peer <peer-address>
(config-crypto-map)# set transform-set <transform-set-name>
(config-crypto-map)# match address <acl-number-or-name>
```

```text
(config-if)# crypto map <map-name>
```
Applies the crypto map to the outbound physical interface facing the peer

### GRE
```text
(config)# access-list <acl-number> permit gre host <tunnel-source-address> host <tunnel-destination-address>
```
ACL matches GRE-encapsulated traffic (protocol 47 between tunnel endpoints)

## Route-Based VPN (IPsec Profile)
```text
(config)# crypto ipsec profile <profile-name>
(ipsec-profile)# set transform-set <transform-set-name>
```
All traffic routed into the tunnel is protected

### GRE
```text
(config-if)# tunnel protection ipsec profile <profile-name>
```
Applied to the GRE tunnel interface alongside `tunnel source`/`tunnel destination`

### VTI
```text
(config)# interface tunnel <tunnel-number>
(config-if)# tunnel mode ipsec ipv4
(config-if)# tunnel source {<ip-address> | <interface-name>}
(config-if)# tunnel destination <ip-address>
(config-if)# tunnel protection ipsec profile <profile-name>
(config-if)# ip address <address> <mask>
```
`tunnel mode ipsec ipv4` replaces GRE with native IPsec encapsulation
- No separate GRE header is added
