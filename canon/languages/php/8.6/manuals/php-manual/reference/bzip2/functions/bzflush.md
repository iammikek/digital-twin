<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzflush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzflush

Do nothing

# Description

    bool bzflush(resource $bz)

This function is supposed to force a write of all buffered bzip2 data for the file pointer `bz`, but is implemented as null function in libbz2, and as such does nothing.

# Parameters

`bz`  
The file pointer. It must be valid and must point to a file successfully opened by `bzopen`.

# Return Values

# See Also

bzread

bzwrite
