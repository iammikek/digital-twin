<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-gettrustlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_gettrustlist

Search the trust items

# Description

    array gnupg_gettrustlist(resource $identifier, string $pattern)

# Parameters

`identifier`  

`pattern`  
Expression to limit the list of trust items to only the ones matching the pattern.

# Return Values

On success, this function returns an array of trust items. On failure, this function returns `null`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_gettrustlist` example

</div>

```
<?php
$res = gnupg_init();
$items = gnupg_gettrustlist($res);
print_r($items);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_gettrustlist` example

</div>

```
<?php
$gpg = new gnupg();
$items = $gpg->gettrustlist();
print_r($items);
?>

    
```

</div>
