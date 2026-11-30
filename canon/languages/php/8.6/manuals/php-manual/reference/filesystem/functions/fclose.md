<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fclose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fclose

Closes an open file pointer

# Description

    bool fclose(resource $stream)

The file pointed to by `stream` is closed.

# Parameters

`stream`  
The file pointer must be valid, and must point to a file successfully opened by `fopen` or `fsockopen`.

# Return Values

# Examples

<div class="example">

<div class="title">

A simple `fclose` example

</div>

```
<?php

$handle = fopen('somefile.txt', 'r');

fclose($handle);

?>

    
```

</div>

# See Also

`fopen`, `fsockopen`
