<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_bind

Bind to LDAP directory

# Description

    bool ldap_bind(LDAP\Connection $ldap, [string $dn = null], [string $password = null])

Binds to the LDAP directory with specified RDN and password.

> [!NOTE]
> This function establishes the actual network connection to the LDAP server (since `ldap_connect` only initializes connection parameters). Any options that affect the connection, such as `LDAP_OPT_PROTOCOL_VERSION` or TLS-related options, must be set before calling this function.

# Parameters

`ldap`  

`dn`  

`password`  

If `password` is not specified or is empty, an anonymous bind is attempted. The `dn` can also be left empty for an anonymous bind. This is defined in https://tools.ietf.org/html/rfc2251#section-4.2.2

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using LDAP Bind

</div>

```
<?php

// using ldap bind
$ldaprdn  = 'uname';     // ldap rdn or dn
$ldappass = 'password';  // associated password

// connect to ldap server
$ldapconn = ldap_connect("ldap://ldap.example.com")
    or die("Could not connect to LDAP server.");

if ($ldapconn) {

    // binding to ldap server
    $ldapbind = ldap_bind($ldapconn, $ldaprdn, $ldappass);

    // verify binding
    if ($ldapbind) {
        echo "LDAP bind successful...";
    } else {
        echo "LDAP bind failed...";
    }

}

?>

    
```

</div>

<div class="example">

<div class="title">

Using LDAP Bind Anonymously

</div>

```
<?php

//using ldap bind anonymously

// connect to ldap server
$ldapconn = ldap_connect("ldap://ldap.example.com")
    or die("Could not connect to LDAP server.");

if ($ldapconn) {

    // binding anonymously
    $ldapbind = ldap_bind($ldapconn);

    if ($ldapbind) {
        echo "LDAP bind anonymous successful...";
    } else {
        echo "LDAP bind anonymous failed...";
    }

}

?>

    
```

</div>

# See Also

`ldap_bind_ext`, `ldap_unbind`
