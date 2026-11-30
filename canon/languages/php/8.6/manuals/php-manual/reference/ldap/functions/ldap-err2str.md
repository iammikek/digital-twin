<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-err2str.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_err2str

Convert LDAP error number into string error message

# Description

    string ldap_err2str(int $errno)

Returns the string error message explaining the error number `errno`. While LDAP errno numbers are standardized, different libraries return different or even localized textual error messages. Never check for a specific error message text, but always use an error number to check.

# Parameters

`errno`  
The error number.

# Return Values

Returns the error message, as a string.

# Examples

<div class="example">

<div class="title">

Enumerating all LDAP error messages

</div>

```
<?php
  for ($i=0; $i<100; $i++) {
    printf("Error $i: %s<br />\n", ldap_err2str($i));
  }
?>

    
```

</div>

# See Also

`ldap_errno`, `ldap_error`
