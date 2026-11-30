<!-- Source: PHP Documentation, php/doc-en, reference/opcache/functions/opcache-jit-blacklist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

opcache_jit_blacklist

Blacklists a function from being JIT compiled

# Description

    void opcache_jit_blacklist(Closure $closure)

This function blacklists a particular function from being JIT compiled when Tracing JIT is in use. The function is specified using a `Closure`.

> [!WARNING]
> Any parts of the function that were already JIT compiled remain unaffected and will still be JIT compiled.

# Parameters

`closure`  
The function to blacklist, represented as a first class callable. It is also possible to pass an anonymous function, in which case the anonymous function itself is blacklisted.

# Return Values

# Examples

<div class="example">

<div class="title">

`opcache_jit_blacklist` basic example

</div>

```
<?php
function foo() {
    $x = 1;
    $x += 0;
    ++$x;
    var_dump($x);
}
opcache_jit_blacklist(foo(...));
foo();
?>

   
```

</div>

# See Also

opcache_invalidate

opcache_reset
