<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-clearsignkeys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_clearsignkeys

Removes all keys which were set for signing before

# Description

    bool gnupg_clearsignkeys(resource $identifier)

# Parameters

`identifier`  

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_clearsignkeys` example

</div>

```
<?php
$res = gnupg_init();
gnupg_clearsignkeys($res);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_clearsignkeys` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->clearsignkeys();
?>

    
```

</div>
