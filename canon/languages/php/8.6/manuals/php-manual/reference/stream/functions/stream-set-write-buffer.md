<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-set-write-buffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_set_write_buffer

Sets write file buffering on the given stream

# Description

    int stream_set_write_buffer(resource $stream, int $size)

Sets the buffering for write operations on the given `stream`.

# Parameters

`stream`  
The file pointer.

`size`  
A value of 0 disables write buffering, while a non-zero value requests full buffering with the given size in bytes. Support for write buffering and the interpretation of the requested size depend on the stream.

# Return Values

Returns 0 on success, or another value if the request cannot be honored.

# Examples

<div class="example">

<div class="title">

`stream_set_write_buffer` example

</div>

The following example demonstrates how to use `stream_set_write_buffer` to create an unbuffered stream.

```
<?php
$fp = fopen($file, "w");
if ($fp) {
  if (stream_set_write_buffer($fp, 0) !== 0) {
      // changing the buffering failed
  }
  fwrite($fp, $output);
  fclose($fp);
}
?>

    
```

</div>

# See Also

fopen

fwrite
