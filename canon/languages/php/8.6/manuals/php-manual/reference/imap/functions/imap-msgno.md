<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-msgno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_msgno

Gets the message sequence number for the given UID

# Description

    int imap_msgno(IMAP\Connection $imap, int $message_uid)

Returns the message sequence number for the given `message_uid`.

This function is the inverse of `imap_uid`.

# Parameters

`message_uid`  
The message UID

# Return Values

Returns the message sequence number for the given `message_uid`.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_uid`
