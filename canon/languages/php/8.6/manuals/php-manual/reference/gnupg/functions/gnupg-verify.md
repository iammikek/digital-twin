<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_verify

Verifies a signed text

# Description

    array gnupg_verify(resource $identifier, string $signed_text, string $signature, [string $plaintext])

Verifies the given `signed_text` and returns information about the signature.

# Parameters

`identifier`  

`signed_text`  
The signed text.

`signature`  
The signature. To verify a clearsigned text, set signature to `false`.

`plaintext`  
The plain text. If this optional parameter is passed, it is filled with the plain text.

# Return Values

On success, this function returns information about the signature. On failure, this function returns `false`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_verify` example

</div>

```
<?php
$plaintext = "";
$res = gnupg_init();
// clearsigned
$info = gnupg_verify($res,$signed_text,false,$plaintext);
print_r($info);
// detached signature
$info = gnupg_verify($res,$signed_text,$signature);
print_r($info);
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_verify` example

</div>

```
<?php
$plaintext = "";
$gpg = new gnupg();
// clearsigned
$info = $gpg->verify($signed_text,false,$plaintext);
print_r($info);
// detached signature
$info = $gpg->verify($signed_text,$signature);
print_r($info);
?>

    
```

</div>
