<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-last-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_last_error

Gets the last IMAP error that occurred during this page request

# Description

    string imap_last_error()

Gets the full text of the last IMAP error message that occurred on the current page. The error stack is untouched; calling `imap_last_error` subsequently, with no intervening errors, will return the same error.

# Parameters

# Return Values

Returns the full text of the last IMAP error message that occurred on the current page. Returns `false` if no error messages are available.

# See Also

`imap_errors`
