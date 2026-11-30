<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-self-test.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_self_test

This function runs a self test on the specified module

# Description

    bool mcrypt_module_self_test(string $algorithm, [string $lib_dir])

This function runs the self test on the algorithm specified.

# Parameters

`algorithm`  

`lib_dir`  
The optional `lib_dir` parameter can contain the location where the algorithm module is on the system.

# Return Values

The function returns `true` if the self test succeeds, or `false` when it fails.

# Examples

<div class="example">

<div class="title">

`mcrypt_module_self_test` example

</div>

```
<?php
var_dump(mcrypt_module_self_test(MCRYPT_RIJNDAEL_128)) . "\n";
var_dump(mcrypt_module_self_test(MCRYPT_BOGUS_CYPHER));
?>

   
```

    bool(true)
    bool(false)

       

</div>
