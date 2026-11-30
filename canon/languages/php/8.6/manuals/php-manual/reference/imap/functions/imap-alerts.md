<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-alerts.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_alerts

Returns all IMAP alert messages that have occurred

# Description

    array imap_alerts()

Returns all of the IMAP alert messages generated since the last `imap_alerts` call, or the beginning of the page.

When `imap_alerts` is called, the alert stack is subsequently cleared. The IMAP specification requires that these messages be passed to the user.

# Parameters

# Return Values

Returns an array of all of the IMAP alert messages generated or `false` if no alert messages are available.

# See Also

`imap_errors`
