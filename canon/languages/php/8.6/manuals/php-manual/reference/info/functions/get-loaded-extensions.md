<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/get-loaded-extensions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_loaded_extensions

Returns an array with the names of all modules compiled and loaded

# Description

    array get_loaded_extensions([bool $zend_extensions = false])

This function returns the names of all the modules compiled and loaded in the PHP interpreter.

# Parameters

`zend_extensions`  
Only return Zend extensions, if not then regular extensions, like mysqli are listed. Defaults to `false` (return regular extensions).

# Return Values

Returns an indexed array of all the modules names.

# Examples

<div class="example">

<div class="title">

`get_loaded_extensions` Example

</div>

```
<?php
print_r(get_loaded_extensions());
?>

    
```

    Array
    (
        [0] => Core
        [1] => date
        [2] => libxml
        [3] => pcre
        [4] => sqlite3
        [5] => zlib
        [6] => ctype
        [7] => dom
        [8] => fileinfo
        [9] => filter
        [10] => hash
        [11] => json
        [12] => mbstring
        [13] => SPL
        [14] => PDO
        [15] => session
        [16] => posix
        [17] => Reflection
        [18] => standard
        [19] => SimpleXML
        [20] => pdo_sqlite
        [21] => Phar
        [22] => tokenizer
        [23] => xml
        [24] => xmlreader
        [25] => xmlwriter
        [26] => gmp
        [27] => iconv
        [28] => intl
        [29] => bcmath
        [30] => sodium
        [31] => Zend OPcache
    )

        

</div>

# See Also

`get_extension_funcs`, `extension_loaded`, `dl`, `phpinfo`
