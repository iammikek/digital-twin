<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/isWritable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::isWritable

Returns true if the phar archive can be modified

# Description

    bool Phar::isWritable()

This method returns `true` if `phar.readonly` is `0`, and the actual phar archive on disk is not read-only.

# Parameters

No parameters.

# Return Values

Returns `true` if the phar archive can be modified

# See Also

`Phar::canWrite`, `PharData::isWritable`
