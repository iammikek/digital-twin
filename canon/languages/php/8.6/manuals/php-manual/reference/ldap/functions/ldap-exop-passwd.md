<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-exop-passwd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_exop_passwd

PASSWD extended operation helper

# Description

    string ldap_exop_passwd(LDAP\Connection $ldap, [string $user = ""], [string $old_password = ""], [string $new_password = ""], [array $controls = null])

Performs a PASSWD extended operation.

# Parameters

`ldap`  

`user`  
dn of the user to change the password of.

`old_password`  
The old password of this user. May be omitted depending of server configuration.

`new_password`  
The new password for this user. May be omitted or empty to have a generated password.

`controls`  
If provided, a password policy request control is send with the request and this is filled with an array of [LDAP Controls](#ldap.controls) returned with the request.

# Return Values

Returns the generated password if `new_password` is empty or omitted. Otherwise returns `true` on success and `false` on failure.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 7.3.0   | Support for `controls` added |

# Examples

<div class="example">

<div class="title">

PASSWD extended operation

</div>

```
<?php
$ds = ldap_connect("localhost");  // assuming the LDAP server is on this host

if ($ds) {
    // bind with appropriate dn to give update access
    $bind = ldap_bind($ds, "cn=root, o=My Company, c=US", "secret");
    if (!$bind) {
      echo "Unable to bind to LDAP server";
      exit;
    }

    // use PASSWD EXOP to change the user password for a generated one
    $genpw = ldap_exop_passwd($ds, "cn=root, o=My Company, c=US", "secret");
    if ($genpw) {
      // use the generated password to bind
      $bind = ldap_bind($ds, "cn=root, o=My Company, c=US", $genpw);
    }

    // set the password back to "secret"
    ldap_exop_passwd($ds, "cn=root, o=My Company, c=US", $genpw, "secret");

    ldap_unbind($ds);
} else {
    echo "Unable to connect to LDAP server";
}
?>

    
```

</div>

# See Also

`ldap_exop`, `ldap_parse_exop`
