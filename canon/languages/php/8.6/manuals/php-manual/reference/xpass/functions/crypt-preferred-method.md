<!-- Source: PHP Documentation, php/doc-en, reference/xpass/functions/crypt-preferred-method.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

crypt_preferred_method

Get the prefix of the preferred hash method

# Description

    string crypt_preferred_method()

Get the prefix of the preferred hash method.

# Parameters

# Return Values

Returns a string with the prefix, or `null` in case of an error.

# Examples

<div class="example">

<div class="title">

A `crypt_preferred_method` example

</div>

```
<?php
var_dump(crypt_preferred_method());
?>

   
```

    string(3) "$y$"

       

</div>

# See Also

crypt_gensalt
