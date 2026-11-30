<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-get-cipher-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_get_cipher_name

Gets the name of the specified cipher

# Description

    string mcrypt_get_cipher_name(int $cipher)

    string mcrypt_get_cipher_name(string $cipher)

`mcrypt_get_cipher_name` is used to get the name of the specified cipher.

`mcrypt_get_cipher_name` takes the cipher number as an argument (libmcrypt 2.2.x) or takes the cipher name as an argument (libmcrypt 2.4.x or higher) and returns the name of the cipher or `false`, if the cipher does not exist.

# Parameters

`cipher`  

# Return Values

This function returns the name of the cipher or `false` if the cipher does not exist.

# Examples

<div class="example">

<div class="title">

`mcrypt_get_cipher_name` Example

</div>

```
<?php
   $cipher = MCRYPT_TripleDES;

   echo mcrypt_get_cipher_name($cipher);
?>

   
```

    3DES

       

</div>
