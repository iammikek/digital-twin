<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-open-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_open_string

Read a FDF document from a string

# Description

    resource fdf_open_string(string $fdf_data)

Reads form data from a string.

You can use `fdf_open_string` together with `$HTTP_FDF_DATA` to process FDF form input from a remote client.

# Parameters

`fdf_data`  
The data as returned from a PDF form or created using `fdf_create` and `fdf_save_string`.

# Return Values

Returns a FDF document handle, or `false` on error.

# Examples

<div class="example">

<div class="title">

Accessing the form data

</div>

```
<?php
$fdf = fdf_open_string($HTTP_FDF_DATA);
/* ... */
fdf_close($fdf);
?>

   
```

</div>

# See Also

fdf_open

fdf_close

fdf_create

fdf_save_string
