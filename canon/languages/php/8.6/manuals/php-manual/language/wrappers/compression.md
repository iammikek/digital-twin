<!-- Source: PHP Documentation, php/doc-en, language/wrappers/compression.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_wrapper">

zlib://

</div>

<div data-wrapper="1" role="stream_wrapper">

bzip2://

</div>

<div data-wrapper="1" role="stream_wrapper">

zip://

</div>

<div data-wrapper="1" role="stream_wrapper">

Compression Streams

</div>

# Description

<div data-wrapper="1" role="stream_wrapper">

`compress.zlib://` and `compress.bzip2://`

</div>

<div data-wrapper="1" role="stream_wrapper">

`zlib:` works like `gzopen`, except that the stream can be used with `fread` and the other filesystem functions. This is deprecated due to ambiguities with filenames containing ':' characters; use `compress.zlib://` instead.

</div>

<div data-wrapper="1" role="stream_wrapper">

`compress.zlib://` and `compress.bzip2://` are equivalent to `gzopen` and `bzopen` respectively, and operate even on systems that do not support fopencookie.

</div>

<div data-wrapper="1" role="stream_wrapper">

[ZIP extension](#book.zip) registers `zip:` wrapper. As of PHP 7.2.0 and libzip 1.2.0+, support for the passwords for encrypted archives were added, allowing passwords to be supplied by stream contexts. Passwords can be set using the `'password'` stream context option.

</div>

# Usage

<div data-wrapper="1" role="stream_wrapper">

- `compress.zlib://file.gz`

- `compress.bzip2://file.bz2`

- `zip://archive.zip#dir/file.txt`

</div>

# Options

| Attribute | Supported |
|----|----|
| Restricted by [allow_url_fopen](#ini.allow-url-fopen) | No |
| Allows Reading | Yes |
| Allows Writing | Yes (except `zip://`) |
| Allows Appending | Yes (except `zip://`) |
| Allows Simultaneous Reading and Writing | No |
| Supports `stat` | No, use the normal `file://` wrapper to stat compressed files. |
| Supports `unlink` | No, use the normal `file://` wrapper to unlink compressed files. |
| Supports `rename` | No |
| Supports `mkdir` | No |
| Supports `rmdir` | No |

Wrapper Summary {role="stream_wrapper"}

# See Also
