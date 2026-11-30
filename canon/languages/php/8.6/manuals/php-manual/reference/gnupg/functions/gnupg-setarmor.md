<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-setarmor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_setarmor

Toggle armored output

# Description

    bool gnupg_setarmor(resource $identifier, int $armor)

Toggle the armored output.

# Parameters

`identifier`  

`armor`  
Pass a non-zero integer-value to this function to enable armored-output (default). Pass 0 to disable armored output.

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_setarmor` example

</div>

```
<?php
$res = gnupg_init();
gnupg_setarmor($res,1); // enable armored output;
gnupg_setarmor($res,0); // disable armored output;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_setarmor` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->setarmor(1); // enable armored output;
$gpg->setarmor(0); // disable armored output;
?>

    
```

</div>
