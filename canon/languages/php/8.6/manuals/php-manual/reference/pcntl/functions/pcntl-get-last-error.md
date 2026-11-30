<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-get-last-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_get_last_error

Retrieve the error number set by the last pcntl function which failed

# Description

    int pcntl_get_last_error()

Retrieve the error number (`errno`) set by the last pcntl function that failed. The system error message associated with the error number may be checked with `pcntl_strerror`.

# Parameters

# Return Values

Returns the error number (`errno`) set by the last pcntl function that failed. If there was no error, 0 is returned.

# Examples

<div class="example">

<div class="title">

`pcntl_get_last_error` example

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

pcntl_strerror
