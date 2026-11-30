<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_delete

Delete an entry from a directory

# Description

    bool ldap_delete(LDAP\Connection $ldap, string $dn, [array $controls = null])

Deletes a particular entry in LDAP directory.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# See Also

`ldap_delete_ext`, `ldap_add`
