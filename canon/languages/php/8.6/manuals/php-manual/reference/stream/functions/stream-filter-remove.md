<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-filter-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_filter_remove

Remove a filter from a stream

# Description

    bool stream_filter_remove(resource $stream_filter)

Removes a stream filter previously added to a stream with `stream_filter_prepend` or `stream_filter_append`. Any data remaining in the filter's internal buffer will be flushed through to the next filter before removing it.

# Parameters

`stream_filter`  
The stream filter to be removed.

# Return Values

# Examples

<div class="example">

<div class="title">

Dynamically refiltering a stream

</div>

```
<?php
/* Open a test file for reading and writing */
$fp = fopen("test.txt", "rw");

$rot13_filter = stream_filter_append($fp, "string.rot13", STREAM_FILTER_WRITE);
fwrite($fp, "This is ");
stream_filter_remove($rot13_filter);
fwrite($fp, "a test\n");

rewind($fp);
fpassthru($fp);
fclose($fp);

?>

    
```

    Guvf vf a test

        

</div>

# See Also

`stream_filter_register`, `stream_filter_append`, `stream_filter_prepend`
