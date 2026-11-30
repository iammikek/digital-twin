<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-getsubscribed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_getsubscribed

List all the subscribed mailboxes

# Description

    array imap_getsubscribed(IMAP\Connection $imap, string $reference, string $pattern)

Gets information about the subscribed mailboxes.

Identical to `imap_getmailboxes`, except that it only returns mailboxes that the user is subscribed to.

# Parameters

`reference`  
`reference` should normally be just the server specification as described in `imap_open`

`pattern`  

# Return Values

Returns an array of objects containing mailbox information. Each object has the attributes `name`, specifying the full name of the mailbox; `delimiter`, which is the hierarchy delimiter for the part of the hierarchy this mailbox is in; and `attributes`. `Attributes` is a bitmask that can be tested against:

- `LATT_NOINFERIORS` - This mailbox has no "children" (there are no mailboxes below this one).

- `LATT_NOSELECT` - This is only a container, not a mailbox - you cannot open it.

- `LATT_MARKED` - This mailbox is marked. Only used by UW-IMAPD.

- `LATT_UNMARKED` - This mailbox is not marked. Only used by UW-IMAPD.

- `LATT_REFERRAL` - This container has a referral to a remote mailbox.

- `LATT_HASCHILDREN` - This mailbox has selectable inferiors.

- `LATT_HASNOCHILDREN` - This mailbox has no selectable inferiors.

The function returns `false` on failure.

# Changelog

| Version | Description |
|---------|-------------|
