<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_create

Create a new FDF document

# Description

    resource fdf_create()

Creates a new FDF document.

This function is needed if one would like to populate input fields in a PDF document with data.

# Parameters

# Return Values

Returns a FDF document handle, or `false` on error.

# Examples

<div class="example">

<div class="title">

Populating a PDF document

</div>

```
<?php
$outfdf = fdf_create();
fdf_set_value($outfdf, "volume", $volume, 0);

fdf_set_file($outfdf, "http:/testfdf/resultlabel.pdf");
fdf_save($outfdf, "outtest.fdf");
fdf_close($outfdf);
Header("Content-type: application/vnd.fdf");
$fp = fopen("outtest.fdf", "r");
fpassthru($fp);
unlink("outtest.fdf");
?>

   
```

</div>

# See Also

fdf_close

fdf_save

fdf_open
