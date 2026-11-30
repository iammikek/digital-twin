<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-set-default.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_set_default

Set the default stream context

# Description

    resource stream_context_set_default(array $options)

Set the default stream context which will be used whenever file operations (`fopen`, `file_get_contents`, etc...) are called without a context parameter. Uses the same syntax as `stream_context_create`.

# Parameters

`options`  
The options to set for the default context.

> [!NOTE]
> `options` must be an associative array of associative arrays in the format `$arr['wrapper']['option'] = $value`.

# Return Values

Returns the default stream context.

# Errors/Exceptions

Throws a ValueError if `options` is not of the form `$arr['wrapper']['option'] = $value`, that is, if one of its elements is not an array or has an integer key.

Throws a ValueError if `options` contains one of the [stream error handling options](#context.stream) `error_mode`, `error_store` or `error_handler`.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | Now throws a ValueError if `options` contains a stream error handling option. |
| 8.0.0 | Now throws a ValueError if `options` is not of the expected form. Previously, an `E_WARNING` was raised. |

# Examples

<div id="stream-context-set-default.example.basic" class="example">

<div class="title">

`stream_context_set_default` example

</div>

```
<?php
$default_opts = [
  'http' => [
    'method' => "GET",
    'header' => "Accept-language: en\r\n" .
                "Cookie: foo=bar",
    'proxy'  => "tcp://10.54.1.39:8000",
  ]
];

$default = stream_context_set_default($default_opts);

/* Sends a regular GET request to proxy server at 10.54.1.39
 * For www.example.com using context options specified in $default_opts
 */
readfile('http://www.example.com');
?>

    
```

</div>

# See Also

`stream_context_create`, `stream_context_get_default`, Listing of supported wrappers with context options ([???](#wrappers)).
