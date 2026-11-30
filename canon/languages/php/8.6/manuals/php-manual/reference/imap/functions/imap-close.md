<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_close

Close an IMAP stream

# Description

    true imap_close(IMAP\Connection $imap, [int $flags = 0])

Closes the imap stream.

# Parameters

`flags`  
If set to `CL_EXPUNGE`, the function will silently expunge the mailbox before closing, removing all messages marked for deletion. You can achieve the same thing by using `imap_expunge`

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `flags` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A `ValueError` is now thrown on invalid `flags` parameter values. Previously, a warning was emitted and the function returned `false`. |

# See Also

`imap_open`
