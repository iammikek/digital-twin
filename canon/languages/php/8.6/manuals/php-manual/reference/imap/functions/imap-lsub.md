<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-lsub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_lsub

List all the subscribed mailboxes

# Description

    array imap_lsub(IMAP\Connection $imap, string $reference, string $pattern)

Gets an array of all the mailboxes that you have subscribed.

# Parameters

`reference`  
`reference` should normally be just the server specification as described in `imap_open`

`pattern`  

# Return Values

Returns an array of all the subscribed mailboxes, .

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_list`, `imap_getmailboxes`
