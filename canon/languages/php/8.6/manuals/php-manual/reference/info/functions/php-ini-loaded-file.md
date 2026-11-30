<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/php-ini-loaded-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

php_ini_loaded_file

Retrieve a path to the loaded php.ini file

# Description

    string php_ini_loaded_file()

Check if a `php.ini` file is loaded, and retrieve its path.

# Parameters

# Return Values

The loaded `php.ini` path, or `false` if one is not loaded.

# Examples

<div class="example">

<div class="title">

`php_ini_loaded_file` example

</div>

```
<?php
$inipath = php_ini_loaded_file();

if ($inipath) {
    echo 'Loaded php.ini: ' . $inipath;
} else {
    echo 'A php.ini file is not loaded';
}
?>

    
```

    Loaded php.ini: /usr/local/php/php.ini

        

</div>

# See Also

`php_ini_scanned_files`, `phpinfo`, [The configuration file](#configuration.file)
