<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzclose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzclose

Close an open gz-file pointer

# Description

    bool gzclose(resource $stream)

Closes the given gz-file pointer.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

# Examples

<div class="example">

<div class="title">

`gzclose` example

</div>

```
<?php
$gz = gzopen('somefile.gz','w9');
gzwrite ($gz, 'I was added to somefile.gz');
gzclose($gz);
?>

    
```

</div>

# See Also

`gzopen`
