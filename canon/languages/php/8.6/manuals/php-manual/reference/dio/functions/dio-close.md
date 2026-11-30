<!-- Source: PHP Documentation, php/doc-en, reference/dio/functions/dio-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dio_close

Closes the file descriptor given by fd

# Description

    void dio_close(resource $fd)

The function `dio_close` closes the file descriptor `fd`.

# Parameters

`fd`  
The file descriptor returned by `dio_open`.

# Return Values

# Examples

<div class="example">

<div class="title">

Closing an open file descriptor

</div>

```
<?php
$fd = dio_open('/dev/ttyS0', O_RDWR);

dio_close($fd);
?>

    
```

</div>

# See Also

`dio_open`
