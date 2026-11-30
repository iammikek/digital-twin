<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-geterror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_geterror

Returns the errortext, if a function fails

# Description

    string gnupg_geterror(resource $identifier)

# Parameters

`identifier`  

# Return Values

Returns an errortext, if an error has occurred, otherwise `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_geterror` example

</div>

```
<?php
$res = gnupg_init();
echo gnupg_geterror($res);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_geterror` example

</div>

```
<?php
$gpg = new gnupg();
echo $gpg->geterror();
?>

    
```

</div>
