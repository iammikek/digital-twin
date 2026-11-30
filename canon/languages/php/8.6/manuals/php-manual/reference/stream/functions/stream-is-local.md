<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-is-local.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_is_local

Checks if a stream is a local stream

# Description

    bool stream_is_local(resource $stream, [resource $context = null])

Checks if a stream, or a URL, is a local one or not.

# Parameters

`stream`  
The stream `resource` or URL to check.

`context`  
Only used if `stream` is a `string`.

# Return Values

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.6.0   | The optional `context` parameter was added. |

# Examples

<div class="example">

<div class="title">

`stream_is_local` example

</div>

Basic usage example.

```
<?php
var_dump(stream_is_local("http://example.com"));
var_dump(stream_is_local("/etc"));
?>

    
```

    bool(false)
    bool(true)

        

</div>
