<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-adddecryptkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_adddecryptkey

Add a key for decryption

# Description

    bool gnupg_adddecryptkey(resource $identifier, string $fingerprint, string $passphrase)

# Parameters

`identifier`  

`fingerprint`  

`passphrase`  
The pass phrase.

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_adddecryptkey` example

</div>

```
<?php
$res = gnupg_init();
gnupg_adddecryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_adddecryptkey` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->adddecryptkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
?>

    
```

</div>
