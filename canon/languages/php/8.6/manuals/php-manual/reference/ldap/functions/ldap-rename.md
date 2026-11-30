<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_rename

Modify the name of an entry

# Description

    bool ldap_rename(LDAP\Connection $ldap, string $dn, string $new_rdn, string $new_parent, bool $delete_old_rdn, [array $controls = null])

The entry specified by `dn` is renamed/moved.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`new_rdn`  
The new RDN.

`new_parent`  
The new parent/superior entry.

`delete_old_rdn`  
If `true` the old RDN value(s) is removed, else the old RDN value(s) is retained as non-distinguished values of the entry.

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Notes

> [!NOTE]
> This function currently only works with LDAPv3. You may have to use `ldap_set_option` prior to binding to use LDAPv3. This function is only available when using OpenLDAP 2.x.x OR Netscape Directory SDK x.x.

# See Also

`ldap_rename_ext`, `ldap_modify`
