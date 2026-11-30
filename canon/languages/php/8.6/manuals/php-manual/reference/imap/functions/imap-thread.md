<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-thread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_thread

Returns a tree of threaded message

# Description

    array imap_thread(IMAP\Connection $imap, [int $flags = SE_FREE])

Gets a tree of a threaded message.

# Parameters

`flags`  

# Return Values

`imap_thread` returns an associative array containing a tree of messages threaded by `REFERENCES`, or `false` on error.

Every message in the current mailbox will be represented by three entries in the resulting array:

- `$thread["XX.num"]` - current message number

- `$thread["XX.next"]`

- `$thread["XX.branch"]`

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imap_thread` Example

</div>

```
<?php

// Here we're outputting the threads of a newsgroup, in HTML

$nntp = imap_open('{news.example.com:119/nntp}some.newsgroup', '', '');
$threads = imap_thread($nntp);

foreach ($threads as $key => $val) {
  $tree = explode('.', $key);
  if ($tree[1] == 'num') {
    $header = imap_headerinfo($nntp, $val);
    echo "<ul>\n\t<li>" . $header->fromaddress . "\n";
  } elseif ($tree[1] == 'branch') {
    echo "\t</li>\n</ul>\n";
  }
}

imap_close($nntp);

?>

    
```

</div>
