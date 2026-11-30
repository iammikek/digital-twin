<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-get-wrappers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_get_wrappers

Retrieve list of registered streams

# Description

    array stream_get_wrappers()

Retrieve list of registered streams available on the running system.

# Parameters

# Return Values

Returns an indexed array containing the name of all stream wrappers available on the running system.

# Examples

<div class="example">

<div class="title">

`stream_get_wrappers` example

</div>

```
<?php
print_r(stream_get_wrappers());
?>

    
```

    Array
    (
        [0] => php
        [1] => file
        [2] => http
        [3] => ftp
        [4] => compress.bzip2
        [5] => compress.zlib
    )

        

</div>

<div class="example">

<div class="title">

Checking for the existence of a stream wrapper

</div>

```
<?php
// check for the existence of the bzip2 stream wrapper
if (in_array('compress.bzip2', stream_get_wrappers())) {
    echo 'compress.bzip2:// support enabled.';
} else {
    echo 'compress.bzip2:// support not enabled.';
}
?>

    
```

</div>

# See Also

stream_wrapper_register
