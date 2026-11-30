<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/globals.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$GLOBALS

</div>

<div data-wrapper="1" role="variable">

References all variables available in global scope

</div>

# Description

<div data-wrapper="1" role="variable">

An associative `array` containing references to all variables which are currently defined in the global scope of the script. The variable names are the keys of the array.

</div>

# Examples

<div id="variable.globals.basic" class="example" role="variable">

<div class="title">

`$GLOBALS` example

</div>

```
<?php

function test()
{
    $foo = "local variable";

    echo '$foo in global scope: ' . $GLOBALS["foo"] . "\n";
    echo '$foo in current scope: ' . $foo . "\n";
}

$foo = "Example content";
test();

?>

    
```

    $foo in global scope: Example content
    $foo in current scope: local variable

        

</div>

> [!WARNING]
> As of PHP 8.1.0, write access to the entire `$GLOBALS` array is no longer supported:
>
> <div id="variable.globals.entire_write_error" class="example">
>
> <div class="title">
>
> writing entire `$GLOBALS` will result in error.
>
> </div>
>
> ```
> <?php
>
> // Generates compile-time error:
> $GLOBALS = [];
> $GLOBALS += [];
> $GLOBALS =& $x;
> $x =& $GLOBALS;
> unset($GLOBALS);
> array_pop($GLOBALS);
> // ...and any other write/read-write operation on $GLOBALS
>
> ?>
>  
>      
> ```
>
> </div>

# Notes

> [!NOTE]
> Unlike all of the other [superglobals](#language.variables.superglobals), `$GLOBALS` has essentially always been available in PHP.

> [!NOTE]
> As of PHP 8.1.0, `$GLOBALS` is now a read-only copy of the global [symbol table](#features.gc.refcounting-basics). That is, global variables cannot be modified via its copy. Previously, `$GLOBALS` array is excluded from the usual by-value behavior of PHP arrays and global variables can be modified via its copy.
>
> <div class="informalexample">
>
> ```
> <?php
>
> // Before PHP 8.1.0
> $a = 1;
>
> $globals = $GLOBALS; // Ostensibly by-value copy
> $globals['a'] = 2;
> var_dump($a); // int(2)
>
> // As of PHP 8.1.0
> // this no longer modifies $a. The previous behavior violated by-value semantics.
> $globals = $GLOBALS;
> $globals['a'] = 1;
>
> // To restore the previous behavior, iterate its copy and assign each property back to $GLOBALS.
> foreach ($globals as $key => $value) {
>     $GLOBALS[$key] = $value;
> }
>
> ?>
>
>      
> ```
>
> </div>
