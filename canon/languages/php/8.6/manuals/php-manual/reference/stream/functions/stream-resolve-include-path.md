<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-resolve-include-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_resolve_include_path

Resolve filename against the include path

# Description

    string stream_resolve_include_path(string $filename)

Resolve `filename` against the include path according to the same rules as `fopen`/`include`.

# Parameters

`filename`  
The filename to resolve.

# Return Values

Returns a `string` containing the resolved absolute filename, .

# Examples

<div class="example">

<div class="title">

`stream_resolve_include_path` example

</div>

Basic usage example.

```
<?php
var_dump(stream_resolve_include_path("test.php"));
?>

    
```

    string(22) "/var/www/html/test.php"

        

</div>
