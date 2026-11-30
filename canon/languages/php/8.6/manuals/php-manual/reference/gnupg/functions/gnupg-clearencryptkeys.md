<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-clearencryptkeys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_clearencryptkeys

Removes all keys which were set for encryption before

# Description

    bool gnupg_clearencryptkeys(resource $identifier)

# Parameters

`identifier`  

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_clearencryptkeys` example

</div>

```
<?php
$res = gnupg_init();
gnupg_clearencryptkeys($res);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_clearencryptkeys` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->clearencryptkeys();
?>

    
```

</div>
