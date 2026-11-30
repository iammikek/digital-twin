<!-- Source: PHP Documentation, php/doc-en, reference/exif/functions/exif-tagname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

exif_tagname

Get the header name for an index

# Description

    string exif_tagname(int $index)

# Parameters

`index`  
The Tag ID for which a Tag Name will be looked up.

# Return Values

Returns the header name, or `false` if `index` is not a defined EXIF tag id.

# Examples

<div class="example">

<div class="title">

`exif_tagname` example

</div>

```
<?php
echo "256: ".exif_tagname(256).PHP_EOL;
echo "257: ".exif_tagname(257).PHP_EOL;
?>

   
```

    256: ImageWidth
    257: ImageLength

       

</div>

# See Also

exif_imagetype

EXIF Specification

EXIF Tags
