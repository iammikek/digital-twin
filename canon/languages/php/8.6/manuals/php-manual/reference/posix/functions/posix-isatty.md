<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-isatty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_isatty

Determine if a file descriptor is an interactive terminal

# Description

    bool posix_isatty(resource $file_descriptor)

Determines if the file descriptor `file_descriptor` refers to a valid terminal type device.

# Parameters

# Return Values

Returns `true` if `file_descriptor` is an open descriptor connected to a terminal and `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now raises an `E_WARNING` when an invalid `file_descriptor` is encountered. |
| 8.4.0 | Set errno (error number) to `EBADF` when the file descriptor/stream passed is invalid. |
| 8.3.0 | Type error `E_WARNING`s are now raised for integer coercions following the usual PHP type coercion semantics. |

# See Also

`posix_ttyname`, `stream_isatty`
