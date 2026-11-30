<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-listscan.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_listscan

Returns the list of mailboxes that matches the given text

# Description

    array imap_listscan(IMAP\Connection $imap, string $reference, string $pattern, string $content)

Returns an array containing the names of the mailboxes that have `content` in the text of the mailbox.

This function is similar to `imap_listmailbox`, but it will additionally check for the presence of the string `content` inside the mailbox data.

# Parameters

`reference`  
`reference` should normally be just the server specification as described in `imap_open`

`pattern`  

`content`  
The searched string

# Return Values

Returns an array containing the names of the mailboxes that have `content` in the text of the mailbox, .

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_listmailbox`, `imap_search`
