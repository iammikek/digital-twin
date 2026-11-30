<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_import

Imports a key

# Description

    array gnupg_import(resource $identifier, string $keydata)

Imports the key `keydata` and returns an array with information about the importprocess.

# Parameters

`identifier`  

`keydata`  
The data key that is being imported.

# Return Values

On success, this function returns and info-array about the importprocess. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_import` example

</div>

```
<?php
$res = gnupg_init();
$info = gnupg_import($res,$keydata);
print_r($info);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_import` example

</div>

```
<?php
$gpg = new gnupg();
$info = $gpg->import($keydata);
print_r($info);
?>

    
```

</div>
