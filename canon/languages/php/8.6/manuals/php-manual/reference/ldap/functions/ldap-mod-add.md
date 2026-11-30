<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-mod-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_mod_add

Add attribute values to current attributes

# Description

    bool ldap_mod_add(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Adds one or more attribute values to the specified `dn`. To add a whole new object see `ldap_add` function.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`entry`  
An associative array listing the attribute values to add. If an attribute was not existing yet it will be added. If an attribute is existing you can only add values to it if it supports multiple values.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Notes

# See Also

`ldap_mod_add_ext`, `ldap_mod_del`, `ldap_mod_replace`, `ldap_modify_batch`
