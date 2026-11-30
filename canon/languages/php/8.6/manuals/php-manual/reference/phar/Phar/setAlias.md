<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/setAlias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::setAlias

Set the alias for the Phar archive

# Description

    true Phar::setAlias(string $alias)

Set the alias for the Phar archive, and write it as the permanent alias for this phar archive. An alias can be used internally to a phar archive to ensure that use of the `phar` stream wrapper to access internal files always works regardless of the location of the phar archive on the filesystem. Another alternative is to rely upon Phar's interception of `include` or to use `Phar::interceptFileFuncs` and use relative paths.

# Parameters

`alias`  
A shorthand string that this archive can be referred to in `phar` stream wrapper access.

# Return Values

# Errors/Exceptions

Throws `UnexpectedValueException` when write access is disabled, and `PharException` if the alias is already in use or any problems were encountered flushing changes to disk.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.4.0   | Phar::setAlias now has a tentative return of `true`. |

# Examples

<div class="example">

<div class="title">

A `Phar::setAlias` example

</div>

```
<?php
try {
    $phar = new Phar('myphar.phar');
    $phar->setAlias('myp.phar');
} catch (Exception $e) {
    // handle error
}
?>

    
```

</div>

# See Also

`Phar::__construct`, `Phar::interceptFileFuncs`
