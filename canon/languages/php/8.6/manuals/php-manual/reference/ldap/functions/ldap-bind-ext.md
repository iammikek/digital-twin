<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-bind-ext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_bind_ext

Bind to LDAP directory

# Description

    LDAP\Result ldap_bind_ext(LDAP\Connection $ldap, [string $dn = null], [string $password = null], [array $controls = null])

Does the same thing as `ldap_bind` but returns an `LDAP\Result` instance to be parsed with `ldap_parse_result`.

# Parameters

See `ldap_bind`

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_bind`, `ldap_parse_result`
