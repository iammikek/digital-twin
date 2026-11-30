<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-decryptverify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_decryptverify

Decrypts and verifies a given text

# Description

    array gnupg_decryptverify(resource $identifier, string $text, string $plaintext)

Decrypts and verifies a given text and returns information about the signature.

# Parameters

`identifier`  

`text`  
The text being decrypted.

`plaintext`  
The parameter `plaintext` gets filled with the decrypted text.

# Return Values

On success, this function returns information about the signature and fills the `plaintext` parameter with the decrypted text. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_decryptverify` example

</div>

```
<?php
$plaintext = "";
$res = gnupg_init();
gnupg_adddecryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
$info = gnupg_decryptverify($res,$text,$plaintext);
print_r($info);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_decryptverify` example

</div>

```
<?php
$plaintext = "";
$gpg = new gnupg();
$gpg->adddecryptkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
$info = $gpg->decryptverify($text,$plaintext);
print_r($info);
?>

    
```

</div>
