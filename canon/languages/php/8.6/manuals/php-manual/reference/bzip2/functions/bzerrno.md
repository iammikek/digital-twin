<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzerrno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzerrno

Returns a bzip2 error number

# Description

    int bzerrno(resource $bz)

Returns the error number of any bzip2 error returned by the given file pointer.

# Parameters

`bz`  
The file pointer. It must be valid and must point to a file successfully opened by `bzopen`.

# Return Values

Returns the error number as an integer.

# See Also

bzerror

bzerrstr
