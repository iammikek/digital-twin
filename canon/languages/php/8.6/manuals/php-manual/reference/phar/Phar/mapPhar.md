<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/mapPhar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::mapPhar

Reads the currently executed file (a phar) and registers its manifest

# Description

    bool Phar::mapPhar([string $alias = null], [int $offset = 0])

This static method can only be used inside a Phar archive's loader stub in order to initialize the phar when it is directly executed, or when it is included in another script.

# Parameters

`alias`  
The alias that can be used in `phar://` URLs to refer to this archive, rather than its full path.

`offset`  
Unused variable, here for compatibility with PEAR's PHP_Archive.

# Return Values

# Errors/Exceptions

`PharException` is thrown if not called directly within PHP execution, if no \_\_HALT_COMPILER(); token is found in the current source file, or if the file cannot be opened for reading.

# Examples

<div class="example">

<div class="title">

A `Phar::mapPhar` example

</div>

mapPhar should be used only inside a phar's loader stub. Use loadPhar to load an external phar into memory.

Here is a sample Phar loader stub that uses mapPhar.

```
<?php
spl_autoload_register(function ($class) {
    include 'phar://me.phar/' . str_replace('_', '/', $class) . '.php';
});
try {
    Phar::mapPhar('me.phar');
    include 'phar://me.phar/startup.php';
} catch (PharException $e) {
    echo $e->getMessage();
    die('Cannot initialize Phar');
}
__HALT_COMPILER();

    
```

</div>

# See Also

`Phar::loadPhar`
