<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-cleardecryptkeys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_cleardecryptkeys

Removes all keys which were set for decryption before

# Description

    bool gnupg_cleardecryptkeys(resource $identifier)

# Parameters

`identifier`  

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_cleardecryptkeys` example

</div>

```
<?php
$res = gnupg_init();
gnupg_cleardecryptkeys($res);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_cleardecryptkeys` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->cleardecryptkeys();
?>

    
```

</div>
