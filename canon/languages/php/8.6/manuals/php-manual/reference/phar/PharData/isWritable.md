<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/isWritable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::isWritable

Returns true if the tar/zip archive can be modified

# Description

    bool PharData::isWritable()

This method returns `true` if the tar/zip archive on disk is not read-only. Unlike `Phar::isWritable`, data-only tar/zip archives can be modified even if `phar.readonly` is set to `1`.

# Parameters

No parameters.

# Return Values

Returns `true` if the tar/zip archive can be modified

# See Also

`Phar::canWrite`, `Phar::isWritable`
