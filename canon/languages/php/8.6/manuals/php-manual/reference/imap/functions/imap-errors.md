<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-errors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_errors

Returns all of the IMAP errors that have occurred

# Description

    array imap_errors()

Gets all of the IMAP errors (if any) that have occurred during this page request or since the error stack was reset.

When `imap_errors` is called, the error stack is subsequently cleared.

# Parameters

# Return Values

This function returns an array of all of the IMAP error messages generated since the last `imap_errors` call, or the beginning of the page. Returns `false` if no error messages are available.

# See Also

`imap_last_error`, `imap_alerts`
