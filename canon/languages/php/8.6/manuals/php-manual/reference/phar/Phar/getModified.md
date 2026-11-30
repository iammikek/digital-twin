<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/getModified.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::getModified

Return whether phar was modified

# Description

    bool Phar::getModified()

This method can be used to determine whether a phar has either had an internal file deleted, or contents of a file changed in some way.

# Parameters

No parameters.

# Return Values

`true` if the phar has been modified since opened, `false` if not.
