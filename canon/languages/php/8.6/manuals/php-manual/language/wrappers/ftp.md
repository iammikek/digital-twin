<!-- Source: PHP Documentation, php/doc-en, language/wrappers/ftp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_wrapper">

ftp://

</div>

<div data-wrapper="1" role="stream_wrapper">

ftps://

</div>

<div data-wrapper="1" role="stream_wrapper">

Accessing FTP(s) URLs

</div>

# Description

<div data-wrapper="1" role="stream_wrapper">

Allows read access to existing files and creation of new files via FTP. If the server does not support passive mode ftp, the connection will fail.

</div>

<div data-wrapper="1" role="stream_wrapper">

You can open files for either reading or writing, but not both simultaneously. If the remote file already exists on the ftp server and you attempt to open it for writing but have not specified the context option `overwrite`, the connection will fail. If you need to overwrite existing files over ftp, specify the `overwrite` option in the context and open the file for writing. Alternatively, you can use the [FTP extension](#ref.ftp).

</div>

<div data-wrapper="1" role="stream_wrapper">

If you have set the [from](#ini.from) directive in `php.ini`, then this value will be sent as the anonymous FTP password.

</div>

# Usage

<div data-wrapper="1" role="stream_wrapper">

- `ftp://example.com/pub/file.txt`

- `ftp://user:password@example.com/pub/file.txt`

- `ftps://example.com/pub/file.txt`

- `ftps://user:password@example.com/pub/file.txt`

</div>

# Options

| Attribute | Supported |
|----|----|
| Restricted by [allow_url_fopen](#ini.allow-url-fopen) | Yes |
| Allows Reading | Yes |
| Allows Writing | Yes (new files/existing files with `overwrite`) |
| Allows Appending | Yes |
| Allows Simultaneous Reading and Writing | No |
| Supports `stat` | `filesize`, `filemtime`, `filetype`, `file_exists`, `is_file`, and `is_dir` elements only. |
| Supports `unlink` | Yes |
| Supports `rename` | Yes |
| Supports `mkdir` | Yes |
| Supports `rmdir` | Yes |

Wrapper Summary {role="stream_wrapper"}

# Notes

> [!NOTE]
> FTPS is only supported when the [openssl](#book.openssl) extension is enabled.
>
> If the server does not support SSL, then the connection falls back to regular unencrypted ftp.

> [!NOTE]
> Files may be appended via the `ftp://` URL wrapper.

# See Also
