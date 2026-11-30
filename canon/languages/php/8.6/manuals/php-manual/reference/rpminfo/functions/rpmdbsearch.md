<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpmdbsearch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpmdbsearch

Search RPM packages

# Description

    array rpmdbsearch(string $pattern, [int $rpmtag = RPMTAG_NAME], [int $rpmmire = -1], [bool $full = false])

Search packages in the system RPM database.

# Parameters

`pattern`  
Value to search for.

`rpmtag`  
Search criterion, which is one of the `RPMTAG_*` constants.

`rpmmire`  
Pattern type, which is one of the `RPMMIRE_*` constants. When \< 0 the criterion must equal the value, and database index is used if possible.

`full`  
If `true` all information headers for the file are retrieved, else only a minimal set.

# Return Values

An `array` of `array` of information, or `null` on error.

# Examples

<div class="example">

<div class="title">

Searching for the package owning a file

</div>

```
<?php
$info = rpmdbsearch("/usr/bin/php", RPMTAG_INSTFILENAMES);
print_r($info);
?>

   
```

    Array
    (
        [0] => Array
            (
                [Name] => php-cli
                [Version] => 7.4.4
                [Release] => 1.fc32
                [Summary] => Command-line interface for PHP
                [Arch] => x86_64
            )

    )

       

</div>

# See Also

rpmaddtag
