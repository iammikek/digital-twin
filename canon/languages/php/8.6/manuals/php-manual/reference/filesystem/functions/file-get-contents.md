<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/file-get-contents.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

file_get_contents

Reads entire file into a string

# Description

    string file_get_contents(string $filename, [bool $use_include_path = false], [resource $context = null], [int $offset = 0], [int $length = null])

This function is similar to `file`, except that `file_get_contents` returns the file in a `string`, starting at the specified `offset` up to `length` bytes. On failure, `file_get_contents` will return `false`.

`file_get_contents` is the preferred way to read the contents of a file into a string. It will use memory mapping techniques if supported by your OS to enhance performance.

> [!NOTE]
> If you're opening a URI with special characters, such as spaces, you need to encode the URI with `urlencode`.

# Parameters

`filename`  
Name of the file to read.

`use_include_path`  
> [!NOTE]
> The `FILE_USE_INCLUDE_PATH` constant can be used to trigger [include path](#ini.include-path) search. This is not possible if [strict typing](#language.types.declarations.strict) is enabled, since `FILE_USE_INCLUDE_PATH` is an `int`. Use `true` instead.

`context`  
A valid context resource created with `stream_context_create`. If you don't need to use a custom context, you can skip this parameter by `null`.

`offset`  
The offset where the reading starts on the original stream. Negative offsets count from the end of the stream.

Seeking (`offset`) is not supported with remote files. Attempting to seek on non-local files may work with small offsets, but this is unpredictable because it works on the buffered stream.

`length`  
Maximum length of data read. The default is to read until end of file is reached. Note that this parameter is applied to the stream processed by the filters.

# Return Values

The function returns the read data .

# Errors/Exceptions

Throws a ValueError if `length` is less than `0`.

An `E_WARNING` level error is generated if `filename` cannot be found, or if seeking to the specified `offset` in the stream fails.

When `file_get_contents` is called on a directory, an `E_WARNING` level error is generated on Windows, and as of PHP 7.4 on other operating systems as well.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `length` is less than `0`. Previously, an `E_WARNING` was raised and `false` was returned. |
| 8.0.0 | `length` is nullable now. |
| 7.1.0 | Support for negative `offset`s has been added. |

# Examples

<div class="example">

<div class="title">

Get and output the source of the homepage of a website

</div>

```
<?php
$homepage = file_get_contents('http://www.example.com/');
echo $homepage;
?>

    
```

</div>

<div class="example">

<div class="title">

Searching within the include_path

</div>

```
<?php
// If strict types are enabled i.e. declare(strict_types=1);
$file = file_get_contents('./people.txt', true);
// Otherwise
$file = file_get_contents('./people.txt', FILE_USE_INCLUDE_PATH);
?>

    
```

</div>

<div class="example">

<div class="title">

Reading a section of a file

</div>

```
<?php
// Read 14 characters starting from the 21st character
$section = file_get_contents('./people.txt', FALSE, NULL, 20, 14);
var_dump($section);
?>

    
```

    string(14) "lle Bjori Ro" 

        

</div>

<div class="example">

<div class="title">

Using stream contexts

</div>

```
<?php
// Create a stream
$opts = [
  'http' => [
    'method' => "GET",
    'header' => "Accept-language: en\r\n" .
                "Cookie: foo=bar",
  ]
];

$context = stream_context_create($opts);

// Open the file using the HTTP headers set above
$file = file_get_contents('http://www.example.com/', false, $context);
?>

    
```

</div>

# Notes

# See Also

`file`, `fgets`, `fread`, `readfile`, `file_put_contents`, `stream_get_contents`, `stream_context_create`, [\$http_response_header](#reserved.variables.httpresponseheader)
