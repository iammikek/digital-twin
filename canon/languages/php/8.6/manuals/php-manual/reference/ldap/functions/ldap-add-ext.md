<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-add-ext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_add_ext

Add entries to LDAP directory

# Description

    LDAP\Result ldap_add_ext(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Does the same thing as `ldap_add` but returns an `LDAP\Result` instance to be parsed with `ldap_parse_result`.

# Parameters

See `ldap_add`

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

# See Also

`ldap_add`, `ldap_parse_result`
