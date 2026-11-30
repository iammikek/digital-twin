<!-- Source: PHP Documentation, php/doc-en, language/context/ftp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_context_option">

FTP context options

</div>

<div data-wrapper="1" role="stream_context_option">

FTP context option listing

</div>

# Description

<div data-wrapper="1" role="stream_context_option">

Context options for `ftp://` and `ftps://` transports.

</div>

# Options

<div data-wrapper="1" role="stream_context_option">

`overwrite` `bool`  
Allow overwriting of already existing files on remote server. Applies to write mode (uploading) only.

Defaults to `false`.

`resume_pos` `int`  
File offset at which to begin transfer. Applies to read mode (downloading) only.

Defaults to `0` (Beginning of File).

`proxy` `string`  
Proxy FTP request via http proxy server. Applies to file read operations only. Ex: `tcp://squid.example.com:8000`.

</div>

# Notes

> [!NOTE]
> Additional context options may be supported by the [underlying transport](#transports.inet). For `ftp://` streams, refer to context options for the `tcp://` transport. For `ftps://` streams, refer to context options for the `ssl://` transport.

# See Also

<div data-wrapper="1" role="stream_context_option">

[???](#wrappers.ftp), [???](#context.socket), [???](#context.ssl)

</div>
