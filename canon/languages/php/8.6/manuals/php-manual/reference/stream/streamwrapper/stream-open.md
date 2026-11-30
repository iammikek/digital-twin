<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_open

Opens file or URL

# Description

    bool streamWrapper::stream_open(string $path, string $mode, int $options, string $opened_path)

This method is called immediately after the wrapper is initialized (f.e. by `fopen` and `file_get_contents`).

# Parameters

`path`  
Specifies the URL that was passed to the original function.

> [!NOTE]
> The URL can be broken apart with `parse_url`. Note that only URLs delimited by :// are supported. : and :/ while technically valid URLs, are not.

`mode`  
The mode used to open the file, as detailed for `fopen`.

> [!NOTE]
> Remember to check if the `mode` is valid for the `path` requested.

`options`  
Holds additional flags set by the streams API. It can hold one or more of the following values OR'd together.

| Flag | Description |
|----|----|
| `STREAM_USE_PATH` | If `path` is relative, search for the resource using the include_path. |
| `STREAM_REPORT_ERRORS` | If this flag is set, you are responsible for raising errors using `trigger_error` during opening of the stream. If this flag is not set, you should not raise any errors. |

`opened_path`  
If the `path` is opened successfully, and `STREAM_USE_PATH` is set in `options`, `opened_path` should be set to the full path of the file/resource that was actually opened.

# Return Values

# Errors/Exceptions

# Notes

# See Also

`fopen`, `parse_url`
