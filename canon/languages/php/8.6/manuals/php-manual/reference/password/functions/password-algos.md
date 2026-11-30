<!-- Source: PHP Documentation, php/doc-en, reference/password/functions/password-algos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

password_algos

Get available password hashing algorithm IDs

# Description

    array password_algos()

Returns a complete list of all registered password hashing algorithm IDs as an `array` of `string`s.

# Parameters

# Return Values

Returns the available password hashing algorithm IDs.

# Examples

<div id="password-algos.example.basic" class="example">

<div class="title">

Basic `password_algos` usage

</div>

```
<?php
print_r(password_algos());
?>

   
```

    Array
    (
        [0] => 2y
        [1] => argon2i
        [2] => argon2id
    )

       

</div>
