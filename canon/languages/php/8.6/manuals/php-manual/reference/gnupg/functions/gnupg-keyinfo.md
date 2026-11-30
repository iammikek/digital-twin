<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-keyinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_keyinfo

Returns an array with information about all keys that matches the given pattern

# Description

    array gnupg_keyinfo(resource $identifier, string $pattern)

# Parameters

`identifier`  

`pattern`  
The pattern being checked against the keys.

# Return Values

Returns an array with information about all keys that matches the given pattern or `false`, if an error has occurred.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_keyinfo` example

</div>

```
<?php
$res = gnupg_init();
$info = gnupg_keyinfo($res, 'test');
print_r($info);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_keyinfo` example

</div>

```
<?php
$gpg = new gnupg();
$info = $gpg->keyinfo("test");
print_r($info);
?>

    
```

</div>
