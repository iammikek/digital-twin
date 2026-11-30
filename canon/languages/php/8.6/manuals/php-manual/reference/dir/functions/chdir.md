<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/chdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

chdir

Change directory

# Description

    bool chdir(string $directory)

Changes PHP's current directory to `directory`.

# Parameters

`directory`  
The new current directory

# Return Values

# Errors/Exceptions

Throws an error of level `E_WARNING` on failure.

# Examples

<div class="example">

<div class="title">

`chdir` example

</div>

```
<?php

// current directory
echo getcwd() . "\n";

chdir('public_html');

// current directory
echo getcwd() . "\n";

?>

    
```

    /home/vincent
    /home/vincent/public_html

        

</div>

# Notes

> [!CAUTION]
> If the PHP interpreter has been built with ZTS (Zend Thread Safety) enabled, any changes to the current directory made through `chdir` will be invisible to the operating system. All built-in PHP functions will still respect the change in current directory; but external library functions called using [FFI](#book.ffi) will not. You can tell whether your copy of PHP was built with ZTS enabled using `php -i` or the built-in constant `PHP_ZTS`.

# See Also

`getcwd`
