<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_create

Creates a stream context

# Description

    resource stream_context_create([array $options = null], [array $params = null])

Creates and returns a stream context with any options supplied in `options` preset.

# Parameters

`options`  
Must be an associative array of associative arrays in the format `$arr['wrapper']['option'] = $value`, or `null`. Refer to [context options](#context) for a list of available wrappers and options.

Defaults to `null`.

`params`  
Must be an associative array in the format `$arr['parameter'] = $value`, or `null`. Refer to [context parameters](#context.params) for a listing of standard stream parameters.

# Return Values

A stream context `resource`.

# Errors/Exceptions

Throws a ValueError if `options`, or the `options` entry of `params`, is not of the form `$arr['wrapper']['option'] = $value`, that is, if one of its elements is not an array or has an integer key.

Throws a TypeError if the `options` entry of `params` is not an array.

Throws a TypeError if the `notification` entry of `params` is not a valid callback.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a TypeError if the `notification` entry of `params` is not a valid callback. |
| 8.0.0 | `options` and `params` are now nullable. |
| 8.0.0 | Now throws a ValueError if `options`, or the `options` entry of `params`, is not of the expected form, and a TypeError if the `options` entry of `params` is not an array. Previously, an `E_WARNING` was raised. |

# Examples

<div class="example">

<div class="title">

Using `stream_context_create`

</div>

```
<?php
$opts = [
  'http' => [
    'method' => "GET",
    // Use CRLF \r\n to separate multiple headers
    'header' => "Accept-language: en\r\n" .
                "Cookie: foo=bar",
  ]
];

$context = stream_context_create($opts);

/* Sends an http request to www.example.com
   with additional headers shown above */
$fp = fopen('http://www.example.com', 'r', false, $context);
fpassthru($fp);
fclose($fp);
?>

   
```

</div>

# See Also

stream_context_set_option

Listing of supported wrappers (

)

Context options (

)
