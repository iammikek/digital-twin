<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-get-filters.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_get_filters

Retrieve list of registered filters

# Description

    array stream_get_filters()

Retrieve the list of registered filters on the running system.

# Parameters

# Return Values

Returns an indexed array containing the name of all stream filters available.

# Examples

<div class="example">

<div class="title">

Using `stream_get_filters`

</div>

```
<?php
$streamlist = stream_get_filters();
print_r($streamlist);
?>

    
```

    Array (
      [0] => string.rot13
      [1] => string.toupper
      [2] => string.tolower
      [3] => string.base64
      [4] => string.quoted-printable
    )

        

</div>

# See Also

stream_filter_register

stream_get_wrappers
