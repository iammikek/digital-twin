<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-undelete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_undelete

Unmark the message which is marked deleted

# Description

    true imap_undelete(IMAP\Connection $imap, string $message_nums, [int $flags = 0])

Removes the deletion flag for a specified message, which is set by `imap_delete` or `imap_mail_move`.

# Parameters

`message_nums`  
A `string` representing one or more messages in IMAP4-style sequence format (`"n"`, `"n:m"`, or combination of these delimited by commas).

`flags`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_delete`, `imap_mail_move`
