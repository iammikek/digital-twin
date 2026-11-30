<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-setsignmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_setsignmode

Sets the mode for signing

# Description

    bool gnupg_setsignmode(resource $identifier, int $signmode)

Sets the mode for signing.

# Parameters

`identifier`  

`sigmode`  
The mode for signing.

`signmode` takes a constant indicating what type of signature should be produced. The possible values are `GNUPG_SIG_MODE_NORMAL`, `GNUPG_SIG_MODE_DETACH` and `GNUPG_SIG_MODE_CLEAR`. By default `GNUPG_SIG_MODE_CLEAR` is used.

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_setsignmode` example

</div>

```
<?php
$res = gnupg_init();
gnupg_setsignmode($res,GNUPG_SIG_MODE_DETACH); // produce a detached signature
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_setsignmode` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->setsignmode(gnupg::SIG_MODE_DETACH); // produce a detached signature
?>

    
```

</div>
