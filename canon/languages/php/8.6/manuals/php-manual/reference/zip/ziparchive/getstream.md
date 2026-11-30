<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getStream

Get a file handler to the entry defined by its name (read only)

# Description

    resource ZipArchive::getStream(string $name)

Get a file handler to the entry defined by its name. For now, it only supports read operations.

# Parameters

`name`  
The name of the entry to use.

# Return Values

Returns a file pointer (resource) on success.

# Examples

<div class="example">

<div class="title">

Get the entry contents with `fread` and store it

</div>

```
<?php
$contents = '';
$z = new ZipArchive();
if ($z->open('test.zip')) {
    $fp = $z->getStream('test');
    if(!$fp) exit("failed\n");

    while (!feof($fp)) {
        $contents .= fread($fp, 2);
    }

    fclose($fp);
    file_put_contents('t',$contents);
    echo "done.\n";
}
?>

     
```

</div>

<div class="example">

<div class="title">

Same as the previous example but with `fopen` and the zip stream wrapper

</div>

```
<?php
$contents = '';
$fp = fopen('zip://' . dirname(__FILE__) . '/test.zip#test', 'r');
if (!$fp) {
    exit("cannot open\n");
}
while (!feof($fp)) {
    $contents .= fread($fp, 2);
}
echo "$contents\n";
fclose($fp);
echo "done.\n";
?>

     
```

</div>

<div class="example">

<div class="title">

Stream wrapper and image, can be used with the xml function as well

</div>

```
<?php
$im = imagecreatefromgif('zip://' . dirname(__FILE__) . '/test_im.zip#pear_item.gif');
imagepng($im, 'a.png');
?>

     
```

</div>

# See Also

ZipArchive::getStreamIndex, ZipArchive::getStreamName, [Compression Streams](#wrappers.compression)
