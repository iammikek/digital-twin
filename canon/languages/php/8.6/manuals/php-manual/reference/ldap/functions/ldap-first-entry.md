<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-first-entry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_first_entry

Return first result id

# Description

    LDAP\ResultEntry ldap_first_entry(LDAP\Connection $ldap, LDAP\Result $result)

Returns the entry identifier for first entry in the result. This entry identifier is then supplied to `ldap_next_entry` routine to get successive entries from the result.

Entries in the LDAP result are read sequentially using the `ldap_first_entry` and `ldap_next_entry` functions.

# Parameters

`ldap`  

`result`  

# Return Values

Returns an `LDAP\ResultEntry` instance,.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_get_entries`
