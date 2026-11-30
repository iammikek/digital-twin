<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpmdbinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpmdbinfo

Get information from installed RPM

# Description

    array rpmdbinfo(string $nevr, [bool $full = false])

Retrieve information about an installed package, from the system RPM database.

# Parameters

`nevr`  
Name with optional epoch, version and release.

`full`  
If `true` all information headers for the file are retrieved, else only a minimal set.

# Return Values

An `array` of `array` of information, or `null` on error.

# Examples

<div class="example">

<div class="title">

A `rpmdbinfo` example

</div>

```
<?php
rpmaddtag(RPMTAG_INSTALLTIME);
$info = rpmdbinfo("php-pecl-rpminfo");
print_r($info);
?>

   
```

    Array
    (
        [0] => Array
            (
                [Name] => php-pecl-rpminfo
                [Version] => 0.4.2
                [Release] => 1.fc31
                [Summary] => RPM information
                [Installtime] => 1586244687
                [Arch] => x86_64
            )
    )

       

</div>

# See Also

rpmaddtag
