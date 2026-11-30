<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getfromname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getFromName

Returns the entry contents using its name

# Description

    string ZipArchive::getFromName(string $name, [int $len = 0], [int $flags = 0])

Returns the entry contents using its name.

# Parameters

`name`  
Name of the entry

`len`  
The length to be read from the entry. If `0`, then the entire entry is read.

`flags`  
The flags to use to find the entry. The following values may be ORed.

- `ZipArchive::FL_UNCHANGED`

- `ZipArchive::FL_COMPRESSED`

- `ZipArchive::FL_NOCASE`

# Return Values

Returns the contents of the entry on success.

# Examples

<div class="example">

<div class="title">

Get the file contents

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test1.zip') === TRUE) {
    echo $zip->getFromName('testfromfile.php');
    $zip->close();
} else {
    echo 'failed';
}
?>

     
```

</div>

<div class="example">

<div class="title">

Convert an image from a zip entry

</div>

```
<?php
$z = new ZipArchive();
if ($z->open(dirname(__FILE__) . '/test_im.zip')) {
    $im_string = $z->getFromName("pear_item.gif");
    $im = imagecreatefromstring($im_string);
    imagepng($im, 'b.png');
}
?>

     
```

</div>

# See Also

ZipArchive::getFromIndex
