<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-encrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_encrypt

Encrypts a given text

# Description

    string gnupg_encrypt(resource $identifier, string $plaintext)

Encrypts the given `plaintext` with the keys, which were set with [gnupg_addencryptkey](#function.gnupg-addencryptkey) before and returns the encrypted text.

# Parameters

`identifier`  

`plaintext`  
The text being encrypted.

# Return Values

On success, this function returns the encrypted text. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_encrypt` example

</div>

```
<?php
$res = gnupg_init();
gnupg_addencryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC");
$enc = gnupg_encrypt($res, "just a test");
echo $enc;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_encrypt` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->addencryptkey("8660281B6051D071D94B5B230549F9DC851566DC");
$enc = $gpg->encrypt("just a test");
echo $enc;
?>

    
```

</div>
