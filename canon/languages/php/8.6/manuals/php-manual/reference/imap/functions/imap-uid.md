<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-uid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_uid

This function returns the UID for the given message sequence number

# Description

    int imap_uid(IMAP\Connection $imap, int $message_num)

This function returns the UID for the given message sequence number. An UID is a unique identifier that will not change over time while a message sequence number may change whenever the content of the mailbox changes.

This function is the inverse of `imap_msgno`.

# Parameters

`message_num`  
The message number.

# Return Values

The UID of the given message.

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> This function is not supported by POP3 mailboxes.

# See Also

`imap_msgno`
