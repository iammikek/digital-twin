<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/feof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

feof

Tests for end-of-file on a file pointer

# Description

    bool feof(resource $stream)

Tests for end-of-file on a file pointer.

# Parameters

`stream`  

# Return Values

Returns `true` if the file pointer is at EOF or an error occurs (including socket timeout); otherwise returns `false`.

# Notes

> [!WARNING]
> If a connection opened by `fsockopen` wasn't closed by the server, `feof` will hang. To workaround this, see below example:
>
> <div class="example">
>
> <div class="title">
>
> Handling timeouts with `feof`
>
> </div>
>
> ```
> <?php
> function safe_feof($fp, &$start = NULL) {
>  $start = microtime(true);
>
>  return feof($fp);
> }
>
> /* Assuming $fp is previously opened by fsockopen() */
>
> $start = NULL;
> $timeout = ini_get('default_socket_timeout');
>
> while(!safe_feof($fp, $start) && (microtime(true) - $start) < $timeout)
> {
>  /* Handle */
> }
> ?>
>
>      
> ```
>
> </div>

> [!WARNING]
> If the passed file pointer is not valid you may get an infinite loop, because `feof` fails to return `true`.
>
> <div class="example">
>
> <div class="title">
>
> `feof` example with an invalid file pointer
>
> </div>
>
> ```
> <?php
> // if file can not be read or doesn't exist fopen function returns FALSE
> $file = @fopen("no_such_file", "r");
>
> // FALSE from fopen will issue warning and result in infinite loop here
> while (!feof($file)) {
> }
>
> fclose($file);
> ?>
>
>      
> ```
>
> </div>
