<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_append

Append a string message to a specified mailbox

# Description

    bool imap_append(IMAP\Connection $imap, string $folder, string $message, [string $options = null], [string $internal_date = null])

Appends a string `message` to the specified `folder`.

# Parameters

`folder`  
The mailbox name, see `imap_open` for more information

`message`  
The message to be append, as a string

When talking to the Cyrus IMAP server, you must use "\r\n" as your end-of-line terminator instead of "\n" or the operation will fail

`options`  
If provided, the `options` will also be written to the `folder`

`internal_date`  
If this parameter is set, it will set the INTERNALDATE on the appended message. The parameter should be a date string that conforms to the rfc2060 specifications for a date_time value.

# Return Values

# Changelog

| Version | Description                                     |
|---------|-------------------------------------------------|
| 8.0.0   | `options` and `internal_date` are now nullable. |

# Examples

<div class="example">

<div class="title">

`imap_append` example

</div>

```
<?php
$imap = imap_open("{imap.example.org}INBOX.Drafts", "username", "password");

$check = imap_check($imap);
echo "Msg Count before append: ". $check->Nmsgs . "\n";

imap_append($imap, "{imap.example.org}INBOX.Drafts"
                   , "From: me@example.com\r\n"
                   . "To: you@example.com\r\n"
                   . "Subject: test\r\n"
                   . "\r\n"
                   . "this is a test message, please ignore\r\n"
                   );

$check = imap_check($imap);
echo "Msg Count after append : ". $check->Nmsgs . "\n";

imap_close($imap);
?>

    
```

</div>
