<!-- Source: PHP Documentation, php/doc-en, reference/recode/functions/recode-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

recode_file

Recode from file to file according to recode request

# Description

    bool recode_file(string $request, resource $input, resource $output)

Recode the file referenced by file handle `input` into the file referenced by file handle `output` according to the recode `request`.

# Parameters

`request`  
The desired recode request type

`input`  
A local file handle `resource` for the `input`

`output`  
A local file handle `resource` for the `output`

# Return Values

Returns `false`, if unable to comply, `true` otherwise.

# Examples

<div class="example">

<div class="title">

Basic `recode_file` example

</div>

```
<?php
$input = fopen('input.txt', 'r');
$output = fopen('output.txt', 'w');
recode_file("us..flat", $input, $output);
?>

   
```

</div>

# Notes

This function does not currently process file handles referencing remote files (URLs). Both file handles must refer to local files.

# See Also

fopen
