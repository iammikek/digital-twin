<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_open

Open a ZIP file archive

# Description

    resource zip_open(string $filename)

Opens a new zip archive for reading.

# Parameters

`filename`  
The file name of the ZIP archive to open.

# Return Values

Returns a resource handle for later use with `zip_read` and `zip_close` or returns either `false` or the number of error if `filename` does not exist or in case of other error.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::open. |

# See Also

`zip_read`, `zip_close`
