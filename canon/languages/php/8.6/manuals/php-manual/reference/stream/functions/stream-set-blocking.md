<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-set-blocking.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_set_blocking

Set blocking/non-blocking mode on a stream

# Description

    bool stream_set_blocking(resource $stream, bool $enable)

Sets blocking or non-blocking mode on a `stream`.

This function works for any stream that supports non-blocking mode (currently, regular files and socket streams).

# Parameters

`stream`  
The stream.

`enable`  
If `enable` is `false`, the given stream will be switched to non-blocking mode, and if `true`, it will be switched to blocking mode. This affects calls like `fgets` and `fread` that read from the stream. In non-blocking mode an `fgets` call will always return right away while in blocking mode it will wait for data to become available on the stream.

# Return Values

# Notes

> [!NOTE]
> On Windows, this has no affect on local files. Non-blocking IO for local files is not supported on Windows.

# See Also

stream_select
