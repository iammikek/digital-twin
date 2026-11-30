<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/apiVersion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::apiVersion

Returns the api version

# Description

    string Phar::apiVersion()

Return the API version of the phar file format that will be used when creating phars. The Phar extension supports reading API version 1.0.0 or newer. API version 1.1.0 is required for SHA-256 and SHA-512 hash, and API version 1.1.1 is required to store empty directories.

# Parameters

# Return Values

The API version string as in `"1.0.0"`.

# Examples

<div class="example">

<div class="title">

A `Phar::apiVersion` example

</div>

```
<?php
echo Phar::apiVersion();
?>

    
```

    1.1.1

        

</div>
