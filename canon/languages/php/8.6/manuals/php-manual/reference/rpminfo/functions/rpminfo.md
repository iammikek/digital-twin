<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpminfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpminfo

Get information from a RPM file

# Description

    array rpminfo(string $path, [bool $full = false], [string $error])

Retrieve information about a local file, a RPM package.

# Parameters

`path`  
Path of the RPM file.

`full`  
If `true` all information headers for the file are retrieved, else only a minimal set.

`error`  
If provided, will receive the possible error message, and will avoid a runtime warning.

# Return Values

An `array` of information, or `null` on error.

# Examples

<div class="example">

<div class="title">

A `rpminfo` example

</div>

```
<?php
rpmaddtag(RPMTAG_BUILDTIME);
$info = rpminfo("./php-pecl-rpminfo-0.4.2-1.el8.remi.7.4.x86_64.rpm");
print_r($info);
?>

   
```

    Array
    (
        [Name] => php-pecl-rpminfo
        [Version] => 0.4.2
        [Release] => 1.el8
        [Summary] => RPM information
        [Buildtime] => 1586244821
        [Arch] => x86_64
    )

       

</div>

# See Also

rpmaddtag
