<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-getprotocol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_getprotocol

Returns the currently active protocol for all operations

# Description

    int gnupg_getprotocol(resource $identifier)

# Parameters

`identifier`  

# Return Values

Returns the currently active protocol, which can be one of `GNUPG_PROTOCOL_OpenPGP` or `GNUPG_PROTOCOL_CMS`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_getprotocol` example

</div>

```
<?php
$res = gnupg_init();
echo gnupg_getprotocol($res);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_getprotocol` example

</div>

```
<?php
$gpg = new gnupg();
echo $gpg->getprotocol();
?>

    
```

</div>
