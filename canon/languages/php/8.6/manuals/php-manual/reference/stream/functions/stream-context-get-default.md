<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-context-get-default.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_context_get_default

Retrieve the default stream context

# Description

    resource stream_context_get_default([array $options = null])

Returns the default stream context which is used whenever file operations (`fopen`, `file_get_contents`, etc...) are called without a context parameter. Options for the default context can optionally be specified with this function using the same syntax as `stream_context_create`.

# Parameters

`options`  
`options` must be an associative array of associative arrays in the format `$arr['wrapper']['option'] = $value`, or `null`.

# Return Values

A stream context `resource`.

# Errors/Exceptions

Throws a ValueError if `options` is not of the form `$arr['wrapper']['option'] = $value`, that is, if one of its elements is not an array or has an integer key.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `options` is now nullable. |
| 8.0.0 | Now throws a ValueError if `options` is not of the expected form. Previously, an `E_WARNING` was raised. |

# Examples

<div id="stream-context-get-default.example.basic" class="example">

<div class="title">

Using `stream_context_get_default`

</div>

```
<?php
$default_opts = [
  'http' => [
    'method' => "GET",
    'header' => "Accept-language: en\r\n" .
                "Cookie: foo=bar",
    'proxy' =>  "tcp://10.54.1.39:8000",
  ]
];


$alternate_opts = [
  'http' => [
    'method'  => "POST",
    'header'  => "Content-type: application/x-www-form-urlencoded\r\n" .
                 "Content-length: " . strlen("baz=bomb"),
    'content' => "baz=bomb",
  ]
];

$default = stream_context_get_default($default_opts);
$alternate = stream_context_create($alternate_opts);

/* Sends a regular GET request to proxy server at 10.54.1.39
 * For www.example.com using context options specified in $default_opts
 */
readfile('http://www.example.com');

/* Sends a POST request directly to www.example.com
 * Using context options specified in $alternate_opts
 */
readfile('http://www.example.com', false, $alternate);

?>

    
```

</div>

# See Also

`stream_context_create`, `stream_context_set_default`, Listing of supported wrappers with context options ([???](#wrappers)).
