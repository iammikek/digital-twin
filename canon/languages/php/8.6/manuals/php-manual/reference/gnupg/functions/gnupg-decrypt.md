<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-decrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_decrypt

Decrypts a given text

# Description

    string gnupg_decrypt(resource $identifier, string $text)

Decrypts the given text with the keys, which were set with [gnupg_adddecryptkey](#function.gnupg-adddecryptkey) before.

# Parameters

`identifier`  

`text`  
The text being decrypted.

# Return Values

On success, this function returns the decrypted text. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_decrypt` example

</div>

```
<?php
$res = gnupg_init();
gnupg_adddecryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
$plain = gnupg_decrypt($res,$encrypted_text);
echo $plain;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_decrypt` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->adddecryptkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
$plain = $gpg->decrypt($encrypted_text);
echo $plain;
?>

    
```

</div>
