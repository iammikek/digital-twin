<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-renamemailbox.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_renamemailbox

Rename an old mailbox to new mailbox

# Description

    bool imap_renamemailbox(IMAP\Connection $imap, string $from, string $to)

This function renames on old mailbox to new mailbox (see `imap_open` for the format of `mbox` names).

# Parameters

`from`  
The old mailbox name, see `imap_open` for more information

`to`  
The new mailbox name, see `imap_open` for more information

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_createmailbox`, `imap_deletemailbox`
