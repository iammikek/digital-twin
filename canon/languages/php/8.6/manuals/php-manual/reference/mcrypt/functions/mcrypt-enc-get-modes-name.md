<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-get-modes-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_get_modes_name

Returns the name of the opened mode

# Description

    string mcrypt_enc_get_modes_name(resource $td)

This function returns the name of the mode.

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns the name as a string.

# Examples

<div class="example">

<div class="title">

`mcrypt_enc_get_modes_name` example

</div>

```
<?php
$td = mcrypt_module_open (MCRYPT_CAST_256, '', MCRYPT_MODE_CFB, '');
echo mcrypt_enc_get_modes_name($td). "\n";

$td = mcrypt_module_open ('cast-256', '', 'ecb', '');
echo mcrypt_enc_get_modes_name($td). "\n";
?>

   
```

    CFB
    ECB

       

</div>
