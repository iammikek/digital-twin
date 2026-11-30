<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-listsignatures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_listsignatures

List key signatures

# Description

    array gnupg_listsignatures(resource $identifier, string $keyid)

# Parameters

`identifier`  

`keyid`  
The key ID to list signatures for.

# Return Values

On success, this function returns an array of key signatures. On failure, this function returns `null`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_listsignatures` example

</div>

```
<?php
$res = gnupg_init();
$signatures = gnupg_listsignatures($res, "8660281B6051D071D94B5B230549F9DC851566DC");
print_r($signatures);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_listsignatures` example

</div>

```
<?php
$gpg = new gnupg();
$signatures = $gpg->listsignatures("8660281B6051D071D94B5B230549F9DC851566DC");
print_r($signatures);
?>

    
```

</div>
