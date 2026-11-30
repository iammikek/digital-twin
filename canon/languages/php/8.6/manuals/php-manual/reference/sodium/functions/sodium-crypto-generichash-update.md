<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-generichash-update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_generichash_update

Add message to a hash

# Description

    true sodium_crypto_generichash_update(string $state, string $message)

Appends a message to the internal hash state.

# Parameters

`state`  
The return value of `sodium_crypto_generichash_init`.

`message`  
Data to append to the hashing state.

# Return Values

# Examples

<div id="sodium-crypto-generichash-update.example.basic" class="example">

<div class="title">

`sodium_crypto_generichash_update` example

</div>

```
<?php
$messages = [random_bytes(32), random_bytes(32), random_bytes(16)];
$state = sodium_crypto_generichash_init();
foreach ($messages as $message) {
    sodium_crypto_generichash_update($state, $message);
}
$final = sodium_crypto_generichash_final($state);
var_dump(sodium_bin2hex($final));

$allAtOnce = sodium_crypto_generichash(implode('', $messages));
var_dump(sodium_bin2hex($allAtOnce));
?>

   
```

    string(64) "e16e28bbbbcc39d9f5b1cbc33c41f1d217808640103e57a41f24870f79831e04"
    string(64) "e16e28bbbbcc39d9f5b1cbc33c41f1d217808640103e57a41f24870f79831e04"

       

</div>
