<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-mod-replace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_mod_replace

Replace attribute values with new ones

# Description

    bool ldap_mod_replace(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Replaces one or more attributes from the specified `dn`. It may also add or remove attributes.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`entry`  
An associative array listing the attributes to replace. Sending an empty array as value will remove the attribute, while sending an attribute not existing yet on this entry will add it.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Notes

# See Also

`ldap_mod_replace_ext`, `ldap_mod_del`, `ldap_mod_add`, `ldap_modify_batch`
