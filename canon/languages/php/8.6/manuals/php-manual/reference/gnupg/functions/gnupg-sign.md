<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-sign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_sign

Signs a given text

# Description

    string gnupg_sign(resource $identifier, string $plaintext)

Signs the given `plaintext` with the keys, which were set with [gnupg_addsignkey](#function.gnupg-addsignkey) before and returns the signed text or the signature, depending on what was set with [gnupg_setsignmode](#function.gnupg-setsignmode).

# Parameters

`identifier`  

`plaintext`  
The plain text being signed.

# Return Values

On success, this function returns the signed text or the signature. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_sign` example

</div>

```
<?php
$res = gnupg_init();
gnupg_addsignkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
$signed = gnupg_sign($res, "just a test");
echo $signed;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_sign` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->addsignkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
$signed = $gpg->sign("just a test");
echo $signed;
?>

    
```

</div>
