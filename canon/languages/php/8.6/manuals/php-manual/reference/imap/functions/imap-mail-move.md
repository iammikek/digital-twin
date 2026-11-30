<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-mail-move.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_mail_move

Move specified messages to a mailbox

# Description

    bool imap_mail_move(IMAP\Connection $imap, string $message_nums, string $mailbox, [int $flags = 0])

Moves mail messages specified by `message_nums` to the specified `mailbox`. Note that the mail messages are actually *copied* to the `mailbox`, and the original messages are flagged for deletion. That implies that the messages in `mailbox` are assigned new UIDs.

# Parameters

`message_nums`  
`message_nums` is a range not just message numbers (as described in [RFC2060](https://datatracker.ietf.org/doc/html/rfc2060)).

`mailbox`  
The mailbox name, see `imap_open` for more information

`flags`  
`flags` is a bitmask and may contain the single option:

- `CP_UID` - the sequence numbers contain UIDS

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> `imap_mail_move` will flag the original mail with a delete flag, to successfully delete it a call to the `imap_expunge` function must be made.

# See Also

`imap_mail_copy`
