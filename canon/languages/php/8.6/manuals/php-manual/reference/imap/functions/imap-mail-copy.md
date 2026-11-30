<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-mail-copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_mail_copy

Copy specified messages to a mailbox

# Description

    bool imap_mail_copy(IMAP\Connection $imap, string $message_nums, string $mailbox, [int $flags = 0])

Copies mail messages specified by `message_nums` to specified mailbox.

# Parameters

`message_nums`  
`message_nums` is a range not just message numbers (as described in [RFC2060](https://datatracker.ietf.org/doc/html/rfc2060)).

`mailbox`  
The mailbox name, see `imap_open` for more information

`flags`  
`flags` is a bitmask of one or more of

- `CP_UID` - the sequence numbers contain UIDS

- `CP_MOVE` - Delete the messages from the current mailbox after copying. If this flag is set, the function behaves identically to `imap_mail_move`.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_mail_move`
