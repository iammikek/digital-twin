<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-get-values.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_get_values

Get all values from a result entry

# Description

    array ldap_get_values(LDAP\Connection $ldap, LDAP\ResultEntry $entry, string $attribute)

Reads all the values of the attribute in the entry in the result.

This call needs a `entry`, so needs to be preceded by one of the ldap search calls and one of the calls to get an individual entry.

You application will either be hard coded to look for certain attributes (such as "surname" or "mail") or you will have to use the `ldap_get_attributes` call to work out what attributes exist for a given entry.

# Parameters

`ldap`  

`entry`  

`attribute`  
The attribute name, for example `"cn"`.

# Return Values

Returns an array of values for the attribute on success and `false` on error. The number of values can be found by indexing "count" in the resultant array. Individual values are accessed by integer index in the array. The first index is 0.

LDAP allows more than one entry for an attribute, so it can, for example, store a number of email addresses for one person's directory entry all labeled with the attribute "mail"

<div class="informalexample">

\
    return_value\["count"\] = number of values for attribute\
    return_value\[0\] = first value of attribute\
    return_value\[i\] = ith value of attribute\
    

</div>

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

List all values of the "mail" attribute for a directory entry

</div>

```
<?php
// $ds is a valid LDAP\Connection instance for a directory server

// $sr is a valid search result from a prior call to
//     one of the ldap directory search calls

// $entry is a valid entry identifier from a prior call to
//        one of the calls that returns a directory entry

$values = ldap_get_values($ds, $entry, "mail");

echo $values["count"] . " email addresses for this entry.<br />";

for ($i=0; $i < $values["count"]; $i++) {
    echo $values[$i] . "<br />";
}
?>

    
```

</div>

# See Also

ldap_get_values_len

ldap_get_attributes

ldap_first_attribute
