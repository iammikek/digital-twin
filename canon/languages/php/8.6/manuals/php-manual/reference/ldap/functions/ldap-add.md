<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_add

Add entries to LDAP directory

# Description

    bool ldap_add(LDAP\Connection $ldap, string $dn, array $entry, [array $controls = null])

Add entries in the LDAP directory.

# Parameters

`ldap`  

`dn`  
The distinguished name of an LDAP entity.

`entry`  
An array that specifies the information about the entry. The values in the entries are indexed by individual attributes. In case of multiple values for an attribute, they are indexed using integers starting with 0.

<div class="informalexample">

```
     
<?php
$entry["attribute1"] = "value";
$entry["attribute2"][0] = "value1";
$entry["attribute2"][1] = "value2";
?>
     
        
```

</div>

`controls`  
Array of [LDAP Controls](#ldap.controls) to send with the request.

# Return Values

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Examples

<div class="example">

<div class="title">

Complete example with authenticated bind

</div>

```
<?php
$ds = ldap_connect("localhost");  // assuming the LDAP server is on this host

if ($ds) {
    // bind with appropriate dn to give update access
    $r = ldap_bind($ds, "cn=root, o=My Company, c=US", "secret");

    // prepare data
    $info["cn"] = "John Jones";
    $info["sn"] = "Jones";
    $info["objectclass"] = "person";

    // add data to directory
    $r = ldap_add($ds, "cn=John Jones, o=My Company, c=US", $info);

    ldap_unbind($ds);
} else {
    echo "Unable to connect to LDAP server";
}
?>

    
```

</div>

# Notes

# See Also

`ldap_add_ext`, `ldap_delete`
