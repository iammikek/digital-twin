<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/extension-loaded.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

extension_loaded

Find out whether an extension is loaded

# Description

    bool extension_loaded(string $extension)

Finds out whether the extension is loaded.

# Parameters

`extension`  
The extension name. This parameter is case-insensitive.

You can see the names of various extensions by using `phpinfo` or if you're using the `CGI` or `CLI` version of PHP you can use the `-m` switch to list all available extensions:

    $ php -m
    [PHP Modules]
    xml
    tokenizer
    standard
    sockets
    session
    posix
    pcre
    overload
    mysql
    mbstring
    ctype

    [Zend Modules]

           

# Return Values

Returns `true` if the extension identified by `extension` is loaded, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`extension_loaded` example

</div>

```
<?php
if (!extension_loaded('gd')) {
    if (!dl('gd.so')) {
        exit;
    }
}
?>

    
```

</div>

# See Also

`get_loaded_extensions`, `get_extension_funcs`, `phpinfo`, `dl`, `function_exists`
