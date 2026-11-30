<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-headers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_headers

Returns headers for all messages in a mailbox

# Description

    array imap_headers(IMAP\Connection $imap)

Returns headers for all messages in a mailbox.

# Parameters

# Return Values

Returns an array of string formatted with header info. One element per mail message. Returns `false` on failure.

# Changelog

| Version | Description |
|---------|-------------|
