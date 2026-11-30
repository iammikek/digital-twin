<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-sasl-bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_sasl_bind

Bind to LDAP directory using SASL

# Description

    bool ldap_sasl_bind(LDAP\Connection $ldap, [string $dn = null], [string $password = null], [string $mech = null], [string $realm = null], [string $authc_id = null], [string $authz_id = null], [string $props = null])

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `dn`, `password`, `mech`, `realm`, `authc_id`, `authz_id` and `props` are nullable now. |

# Notes

> [!NOTE]
> `ldap_sasl_bind` requires SASL support (`sasl.h`). Be sure `--with-ldap-sasl` is used when configuring PHP otherwise this function will be undefined.
