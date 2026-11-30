<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getstatusstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getStatusString

Returns the status error message, system and/or zip messages

# Description

    string ZipArchive::getStatusString()

Returns the status error message, system and/or zip messages.

# Parameters

# Return Values

Returns a `string` with the status message.

# Changelog

| Version                | Description                                       |
|------------------------|---------------------------------------------------|
| 8.0.0, PECL zip 1.18.0 | This method can be called on closed archive.      |
| 8.0.0, PECL zip 1.18.0 | This method no longer returns `false` on failure. |
