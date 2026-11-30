<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-check.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_check

Check current mailbox

# Description

    stdClass imap_check(IMAP\Connection $imap)

Checks information about the current mailbox.

# Parameters

# Return Values

Returns the information in an object with following properties:

- `Date` - current system time formatted according to [RFC2822](https://datatracker.ietf.org/doc/html/rfc2822)

- `Driver` - protocol used to access this mailbox: POP3, IMAP, NNTP

- `Mailbox` - the mailbox name

- `Nmsgs` - number of messages in the mailbox

- `Recent` - number of recent messages in the mailbox

Returns `false` on failure.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_check` example

</div>

```
<?php

$imap = imap_check($imap_stream);
var_dump($imap);

?>

    
```

    object(stdClass)(5) {
      ["Date"]=>
      string(37) "Wed, 10 Dec 2003 17:56:54 +0100 (CET)"
      ["Driver"]=>
      string(4) "imap"
      ["Mailbox"]=>
      string(54)
      "{www.example.com:143/imap/user="foo@example.com"}INBOX"
      ["Nmsgs"]=>
      int(1)
      ["Recent"]=>
      int(0)
    }

        

</div>
