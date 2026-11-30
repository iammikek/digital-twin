<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-get-params.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_get_params

Retrieves parameters from a context

# Description

    array stream_context_get_params(resource $context)

Retrieves parameter and options information from the stream or context.

# Parameters

`context`  
A stream `resource` or a [context](#context) `resource`

# Return Values

Returns an associate array containing all context options and parameters.

# Errors/Exceptions

Throws a TypeError if `context` is not a valid stream or stream context `resource`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a TypeError if `context` is not a valid stream or stream context `resource`. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`stream_context_get_params` example

</div>

Basic usage example

```
<?php
$ctx = stream_context_create();
$params = array("notification" => "stream_notification_callback");
stream_context_set_params($ctx, $params);

var_dump(stream_context_get_params($ctx));
?>

    
```

    array(2) {
      ["notification"]=>
      string(28) "stream_notification_callback"
      ["options"]=>
      array(0) {
      }
    }

        

</div>

# See Also

`stream_context_set_option`, `stream_context_set_params`
