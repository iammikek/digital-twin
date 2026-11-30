<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_strerror

Retrieve the system error message associated with the given errno

# Description

    string pcntl_strerror(int $error_code)

Returns the system error message associated with the given `error_code` (`errno`) of the last pcntl function that failed. The `error_code` parameter may be obtained by calling `pcntl_get_last_error`.

# Parameters

`error_code`  
An error number (`errno`), returned by `pcntl_get_last_error`.

# Return Values

Returns the error message, as a string.

# Examples

<div class="example">

<div class="title">

`pcntl_strerror` example

</div>

This example will attempt to wait on child processes in a situation where no child process exists, then will print out the corresponding error message.

```
<?php
$pid = pcntl_wait($status);
if ($pid === -1) {
    $errno = pcntl_get_last_error();
    $message = pcntl_strerror($errno);
    fwrite(STDERR, 'pcntl_wait failed with errno ' . $errno
           . ': ' . $message . PHP_EOL);
}

   
```

    pcntl_wait failed with errno 10: No child processes

       

</div>

# See Also

pcntl_get_last_error
