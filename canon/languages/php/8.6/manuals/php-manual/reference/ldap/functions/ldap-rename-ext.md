<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-rename-ext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_rename_ext

Modify the name of an entry

# Description

    LDAP\Result ldap_rename_ext(LDAP\Connection $ldap, string $dn, string $new_rdn, string $new_parent, bool $delete_old_rdn, [array $controls = null])

Does the same thing as `ldap_rename` but returns an `LDAP\Result` instance to be parsed with `ldap_parse_result`.

# Parameters

See `ldap_rename`

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# See Also

`ldap_rename`, `ldap_parse_result`
