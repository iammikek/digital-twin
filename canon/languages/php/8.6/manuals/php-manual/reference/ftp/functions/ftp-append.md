<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_append

Append the contents of a file to another file on the FTP server

# Description

    bool ftp_append(FTP\Connection $ftp, string $remote_filename, string $local_filename, [int $mode = FTP_BINARY])

`ftp_append` uploads the contents of `local_filename` to the FTP server, appending them to `remote_filename` instead of overwriting it.

# Parameters

`ftp`  

`remote_filename`  
The remote file path to append to.

`local_filename`  
The local file path whose contents are uploaded.

`mode`  
The transfer mode. Must be either `FTP_ASCII` or `FTP_BINARY`.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|
