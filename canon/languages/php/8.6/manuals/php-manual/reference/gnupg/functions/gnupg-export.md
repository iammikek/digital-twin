<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_export

Exports a key

# Description

    string gnupg_export(resource $identifier, string $fingerprint)

Exports the key `fingerprint`.

# Parameters

`identifier`  

`fingerprint`  

# Return Values

On success, this function returns the keydata. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_export` example

</div>

```
<?php
$res = gnupg_init();
$export = gnupg_export($res,"8660281B6051D071D94B5B230549F9DC851566DC");
echo $export;
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_export` example

</div>

```
<?php
$gpg = new gnupg();
$export = $gpg->export("8660281B6051D071D94B5B230549F9DC851566DC");
?>

    
```

</div>
