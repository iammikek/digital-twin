<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-get-dn.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_get_dn

Get the DN of a result entry

# Description

    string ldap_get_dn(LDAP\Connection $ldap, LDAP\ResultEntry $entry)

Finds out the DN of an entry in the result.

# Parameters

`ldap`  

`entry`  

# Return Values

Returns the DN of the result entry and `false` on error.

# Changelog

| Version | Description |
|---------|-------------|
