<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-deletekey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_deletekey

Delete a key from the keyring

# Description

    bool gnupg_deletekey(resource $identifier, string $key, bool $allow_secret)

# Parameters

`identifier`  

`key`  
The key to delete.

`allow_secret`  
It specifies whether to delete secret keys as well.

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_deletekey` example

</div>

```
<?php
$res = gnupg_init();
gnupg_deletekey($res, "8660281B6051D071D94B5B230549F9DC851566DC");
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_deletekey` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->deletekey("8660281B6051D071D94B5B230549F9DC851566DC");
?>

    
```

</div>
