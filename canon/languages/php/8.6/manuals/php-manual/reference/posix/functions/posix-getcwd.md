<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getcwd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getcwd

Pathname of current directory

# Description

    string posix_getcwd()

Gets the absolute pathname of the script's current working directory. On error, it sets errno which can be checked using `posix_get_last_error`

# Parameters

# Return Values

Returns a `string` of the absolute pathname on success. On error, returns `false` and sets errno which can be checked with `posix_get_last_error`.

# Examples

<div class="example">

<div class="title">

`posix_getcwd` example

</div>

This example will return the absolute path of the current working directory of the script.

```
<?php
echo 'My current working directory is '.posix_getcwd();
?>

    
```

</div>

# Notes

> [!NOTE]
> This function can fail on
>
> - Read or Search permission was denied
>
> - Pathname no longer exists
