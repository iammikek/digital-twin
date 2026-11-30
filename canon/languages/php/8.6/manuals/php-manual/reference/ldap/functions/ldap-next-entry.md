<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-next-entry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_next_entry

Get next result entry

# Description

    LDAP\ResultEntry ldap_next_entry(LDAP\Connection $ldap, LDAP\ResultEntry $entry)

Retrieve the entries stored in the result. Successive calls to the `ldap_next_entry` return entries one by one till there are no more entries. The first call to `ldap_next_entry` is made after the call to `ldap_first_entry` with the `entry` as returned from the `ldap_first_entry`.

# Parameters

`ldap`  

`entry`  

# Return Values

Returns an `LDAP\ResultEntry` instance for the next entry in the result whose entries are being read starting with `ldap_first_entry`. If there are no more entries in the result then it returns `false`.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_get_entries`
