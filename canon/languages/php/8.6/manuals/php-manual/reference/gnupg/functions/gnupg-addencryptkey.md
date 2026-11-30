<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-addencryptkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_addencryptkey

Add a key for encryption

# Description

    bool gnupg_addencryptkey(resource $identifier, string $fingerprint)

# Parameters

`identifier`  

`fingerprint`  

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_addencryptkey` example

</div>

```
<?php
$res = gnupg_init();
gnupg_addencryptkey($res,"8660281B6051D071D94B5B230549F9DC851566DC");
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_addencryptkey` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->addencryptkey("8660281B6051D071D94B5B230549F9DC851566DC");
?>

    
```

</div>
