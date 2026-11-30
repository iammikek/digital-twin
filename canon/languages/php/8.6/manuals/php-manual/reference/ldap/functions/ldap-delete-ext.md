<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-delete-ext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_delete_ext

Delete an entry from a directory

# Description

    LDAP\Result ldap_delete_ext(LDAP\Connection $ldap, string $dn, [array $controls = null])

Does the same thing as `ldap_delete` but returns an `LDAP\Result` instance to be parsed with `ldap_parse_result`.

# Parameters

See `ldap_delete`

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_delete`, `ldap_parse_result`
