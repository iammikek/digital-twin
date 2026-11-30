<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/addpattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::addPattern

Add files from a directory by PCRE pattern

# Description

    array ZipArchive::addPattern(string $pattern, [string $path = "."], [array $options = []])

Add files from a directory which match the regular expression `pattern`. The operation is not recursive. The pattern will be matched against the file name only.

# Parameters

`pattern`  
A [PCRE](#book.pcre) pattern against which files will be matched.

`path`  
The directory that will be scanned. Defaults to the current working directory.

`options`  
An associative array of options accepted by ZipArchive::addGlob.

# Return Values

An `array` of added files on success

# Examples

<div id="ziparchive.addpattern.example.basic" class="example">

<div class="title">

ZipArchive::addPattern example

</div>

Add all php scripts and text files from current directory

```
<?php
$zip = new ZipArchive();
$ret = $zip->open('application.zip', ZipArchive::CREATE | ZipArchive::OVERWRITE);
if ($ret !== TRUE) {
    printf('Failed with code %d', $ret);
} else {
    $directory = realpath('.');
    $options = array('add_path' => 'sources/', 'remove_path' => $directory);
    $zip->addPattern('/\.(?:php|txt)$/', $directory, $options);
    $zip->close();
}
?>

   
```

</div>

# See Also

ZipArchive::addFile, ZipArchive::addGlob
