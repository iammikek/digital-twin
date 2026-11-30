<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-get-values-len.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_get_values_len

Get all binary values from a result entry

# Description

    array ldap_get_values_len(LDAP\Connection $ldap, LDAP\ResultEntry $entry, string $attribute)

Reads all the values of the attribute in the entry in the result.

This function is used exactly like `ldap_get_values` except that it handles binary data and not string data.

# Parameters

`ldap`  

`entry`  

`attribute`  

# Return Values

Returns an array of values for the attribute on success and `false` on error. Individual values are accessed by integer index in the array. The first index is 0. The number of values can be found by indexing "count" in the resultant array.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_get_values`
