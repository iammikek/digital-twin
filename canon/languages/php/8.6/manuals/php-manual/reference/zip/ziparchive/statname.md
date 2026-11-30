<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/statname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::statName

Get the details of an entry defined by its name

# Description

    array ZipArchive::statName(string $name, [int $flags = 0])

The function obtains information about the entry defined by its name.

# Parameters

`name`  
Name of the entry

`flags`  
The flags argument specifies how the name lookup should be done. Also, `ZipArchive::FL_UNCHANGED` may be ORed to it to request information about the original file in the archive, ignoring any changes made.

- `ZipArchive::FL_NOCASE`

- `ZipArchive::FL_NODIR`

- `ZipArchive::FL_UNCHANGED`

# Return Values

Returns an array containing the entry details .

# Examples

<div class="example">

<div class="title">

Dump the stat info of an entry

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip');
if ($res === TRUE) {
    print_r($zip->statName('foobar/baz'));
    $zip->close();
} else {
    echo 'failed, code:' . $res;
}
?>

     
```

    Array
    (
        [name] => foobar/baz
        [index] => 3
        [crc] => 499465816
        [size] => 27
        [mtime] => 1123164748
        [comp_size] => 24
        [comp_method] => 8
    )

         

</div>
