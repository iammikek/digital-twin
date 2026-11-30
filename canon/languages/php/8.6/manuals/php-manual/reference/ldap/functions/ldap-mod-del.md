<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-mod-del.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_mod_del

Delete attribute values from current attributes

# Description

    bool ldap_mod_del(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Removes one or more attribute values from the specified `dn`. Object deletions are done by the `ldap_delete` function.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`entry`  
An associative array listing the attributes to modify, where each key is an attribute name and each value is a single value or an array of values to remove from that attribute. Sending an empty array as value will remove the whole attribute. Removing a value or an attribute that the entry does not hold fails. The array must not be empty, otherwise a ValueError is thrown.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# See Also

`ldap_mod_del_ext`, `ldap_mod_add`, `ldap_mod_replace`, `ldap_modify_batch`
