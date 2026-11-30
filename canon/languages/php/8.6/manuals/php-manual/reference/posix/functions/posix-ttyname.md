<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-ttyname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_ttyname

Determine terminal device name

# Description

    string posix_ttyname(resource $file_descriptor)

Returns a `string` for the absolute path to the current terminal device that is open on the file descriptor `file_descriptor`.

# Parameters

# Return Values

On success, returns a `string` of the absolute path of the `file_descriptor`. On failure, returns `false`

# Errors/Exceptions

On invalid `file_descriptor` integer values an `E_WARNING` is raised.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `last_error` is now set to `EBADF` when an invalid `file_descriptor` is encountered. |
| 8.3.0 | Type error `E_WARNING`s are now raised for integer coercions following the usual PHP type coercion semantics. |
| 8.3.0 | On invalid `file_descriptor` integer values an `E_WARNING` is now raised. |

# See Also

`posix_isatty`, `stream_isatty`
