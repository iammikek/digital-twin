<!-- Source: PHP Documentation, php/doc-en, reference/hash/hashcontext/debuginfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

HashContext::\_\_debugInfo

Returns debugging information about the hashing context

# Description

    array HashContext::__debugInfo()

This method is not meant to be called directly; it is invoked by `var_dump` and related functions when inspecting a `HashContext` instance.

# Parameters

# Return Values

Returns an associative array of debugging information. It contains an `algo` key holding the name of the hashing algorithm in use by the context.

# Examples

<div class="example">

<div class="title">

HashContext::\_\_debugInfo example

</div>

```
<?php
$ctx = hash_init('sha256');
var_dump($ctx);
?>

   
```

    object(HashContext)#1 (1) {
      ["algo"]=>
      string(6) "sha256"
    }

       

</div>

# See Also

hash_init

var_dump
