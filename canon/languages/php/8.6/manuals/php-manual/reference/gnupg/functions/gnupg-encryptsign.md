<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-encryptsign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_encryptsign

Encrypts and signs a given text

# Description

    string gnupg_encryptsign(resource $identifier, string $plaintext)

Encrypts and signs the given `plaintext` with the keys, which were set with [gnupg_addsignkey](#function.gnupg-addsignkey) and [gnupg_addencryptkey](#function.gnupg-addencryptkey) before and returns the encrypted and signed text.

# Parameters

`identifier`  

`plaintext`  
The text being encrypted.

# Return Values

On success, this function returns the encrypted and signed text. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_encryptsign` example

</div>

```
<?php
$res = gnupg_init();
gnupg_addencryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC");
gnupg_addsignkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
$enc = gnupg_encryptsign($res, "just a test");
echo $enc;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_encryptsign` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->addencryptkey("8660281B6051D071D94B5B230549F9DC851566DC");
$gpg->addsignkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
$enc = $gpg->encryptsign("just a test");
echo $enc;
?>

    
```

</div>
