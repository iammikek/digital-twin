<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-get-entries.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_get_entries

Get all result entries

# Description

    array ldap_get_entries(LDAP\Connection $ldap, LDAP\Result $result)

Reads multiple entries from the given result, and then reading the attributes and multiple values.

# Parameters

`ldap`  

`result`  

# Return Values

Returns a complete result information in a multi-dimensional array on success,.

The structure of the array is as follows. The attribute index is converted to lowercase. (Attributes are case-insensitive for directory servers, but not when used as array indices.)

<div class="informalexample">

    return_value["count"] = number of entries in the result
    return_value[0] : refers to the details of first entry

    return_value[i]["dn"] =  DN of the ith entry in the result

    return_value[i]["count"] = number of attributes in ith entry
    return_value[i][j] = NAME of the jth attribute in the ith entry in the result

    return_value[i]["attribute"]["count"] = number of values for
                                            attribute in ith entry
    return_value[i]["attribute"][j] = jth value of attribute in ith entry

        

</div>

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`ldap_first_entry`, `ldap_next_entry`
