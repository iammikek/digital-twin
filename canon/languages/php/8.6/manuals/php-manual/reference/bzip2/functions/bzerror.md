<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzerror

Returns the bzip2 error number and error string in an array

# Description

    array bzerror(resource $bz)

Returns the error number and error string of any bzip2 error returned by the given file pointer.

# Parameters

`bz`  
The file pointer. It must be valid and must point to a file successfully opened by `bzopen`.

# Return Values

Returns an associative array, with the error code in the `errno` entry, and the error message in the `errstr` entry.

# Examples

<div class="example">

<div class="title">

`bzerror` example

</div>

```
<?php
$error = bzerror($bz);

echo $error["errno"];
echo $error["errstr"];
?>

   
```

</div>

# See Also

bzerrno

bzerrstr
