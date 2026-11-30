<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-mod-del-ext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_mod_del_ext

Delete attribute values from current attributes

# Description

    LDAP\Result ldap_mod_del_ext(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Does the same thing as `ldap_mod_del` but returns an `LDAP\Result` instance to be parsed with `ldap_parse_result`.

# Parameters

See `ldap_mod_del`

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# See Also

`ldap_mod_del`, `ldap_parse_result`
