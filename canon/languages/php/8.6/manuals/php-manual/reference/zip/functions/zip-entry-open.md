<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-entry-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_entry_open

Open a directory entry for reading

# Description

    bool zip_entry_open(resource $zip_dp, resource $zip_entry, [string $mode = "rb"])

Opens a directory entry in a zip file for reading.

# Parameters

`zip_dp`  
A valid resource handle returned by `zip_open`.

`zip_entry`  
A directory entry returned by `zip_read`.

`mode`  
Any of the modes specified in the documentation of `fopen`.

> [!NOTE]
> Currently, `mode` is ignored and is always `"rb"`. This is due to the fact that zip support in PHP is read only access.

# Return Values

> [!NOTE]
> Unlike `fopen` and other similar functions, the return value of `zip_entry_open` only indicates the result of the operation and is not needed for reading or closing the directory entry.

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.0.0   | This function is deprecated in favor of the Object API. |

# See Also

`zip_entry_close`, `zip_entry_read`
