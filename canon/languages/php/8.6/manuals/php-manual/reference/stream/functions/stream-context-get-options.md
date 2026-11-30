<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-get-options.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_get_options

Retrieve options for a stream/wrapper/context

# Description

    array stream_context_get_options(resource $stream_or_context)

Returns an array of options on the specified stream or context.

# Parameters

`stream_or_context`  
The `stream` or `context` to get options from

# Return Values

Returns an associative array with the options.

# Errors/Exceptions

Throws a TypeError if `stream_or_context` is not a valid stream or stream context `resource`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a TypeError if `stream_or_context` is not a valid stream or stream context `resource`. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div id="stream-context-get-options.example.basic" class="example">

<div class="title">

`stream_context_get_options` example

</div>

```
<?php
$params = array("method" => "POST");

stream_context_set_default(array("http" => $params));

var_dump(stream_context_get_options(stream_context_get_default()));

?>

    
```

    array(1) {
      ["http"]=>
      array(1) {
        ["method"]=>
        string(4) "POST"
      }
    }

        

</div>
