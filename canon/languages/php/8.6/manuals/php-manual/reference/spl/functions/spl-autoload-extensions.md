<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload-extensions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload_extensions

Register and return default file extensions for spl_autoload

# Description

    string spl_autoload_extensions([string $file_extensions = null])

This function can modify and check the file extensions that the built in `__autoload` fallback function `spl_autoload` will be using.

> [!NOTE]
> There should not be a space between the defined file extensions.

# Parameters

`file_extensions`  
If `null`, it simply returns the current list of extensions each separated by comma. To modify the list of file extensions, simply invoke the functions with the new list of file extensions to use in a single string with each extensions separated by comma.

# Return Values

A comma delimited list of default file extensions for `spl_autoload`.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.0.0   | `file_extensions` is now nullable. |

# Examples

<div class="example">

<div class="title">

`spl_autoload_extensions` example

</div>

```
<?php
spl_autoload_extensions(".php,.inc");
?>

   
```

</div>
