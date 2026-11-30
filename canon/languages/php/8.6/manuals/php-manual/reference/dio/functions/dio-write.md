<!-- Source: PHP Documentation, php/doc-en, reference/dio/functions/dio-write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dio_write

Writes data to fd with optional truncation at length

# Description

    int dio_write(resource $fd, string $data, [int $len = 0])

`dio_write` writes up to `len` bytes from `data` to file `fd`.

# Parameters

`fd`  
The file descriptor returned by `dio_open`.

`data`  
The written data.

`len`  
The length of data to write in bytes. If not specified, the function writes all the data to the specified file.

# Return Values

Returns the number of bytes written to `fd`.

# See Also

`dio_read`
