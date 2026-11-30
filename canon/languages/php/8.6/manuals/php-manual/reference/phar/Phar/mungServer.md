<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/mungServer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::mungServer

Defines a list of up to 4 \$\_SERVER variables that should be modified for execution

# Description

    void Phar::mungServer(array $variables)

`Phar::mungServer` should only be called within the stub of a phar archive.

Defines a list of up to 4 `$_SERVER` variables that should be modified for execution. Variables that can be modified to remove traces of phar execution are `REQUEST_URI`, `PHP_SELF`, `SCRIPT_NAME` and `SCRIPT_FILENAME`.

On its own, this method does nothing. Only when combined with `Phar::webPhar` does it take effect, and only when the requested file is a PHP file to be parsed. Note that the `PATH_INFO` and `PATH_TRANSLATED` variables are always modified.

The original values of variables that are modified are stored in the SERVER array with `PHAR_` prepended, so for instance `SCRIPT_NAME` would be saved as `PHAR_SCRIPT_NAME`.

# Parameters

`variables`  
An array of any of the strings `REQUEST_URI`, `PHP_SELF`, `SCRIPT_NAME` and `SCRIPT_FILENAME`. Other values trigger an exception, and `Phar::mungServer` is case-sensitive.

# Return Values

No return.

# Errors/Exceptions

Throws `UnexpectedValueException` if any problems are found with the passed in data.

# Examples

<div class="example">

<div class="title">

A `Phar::mungServer` example

</div>

```
<?php
// example stub
Phar::mungServer(array('REQUEST_URI'));
Phar::webPhar();
__HALT_COMPILER();
?>

    
```

</div>

# See Also

`Phar::webPhar`, `Phar::setStub`
