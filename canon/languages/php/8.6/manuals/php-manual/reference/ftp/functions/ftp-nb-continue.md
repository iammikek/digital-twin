<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-nb-continue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_nb_continue

Continues retrieving/sending a file (non-blocking)

# Description

    int ftp_nb_continue(FTP\Connection $ftp)

Continues retrieving/sending a file non-blocking.

# Parameters

`ftp`  

# Return Values

Returns `FTP_FAILED` or `FTP_FINISHED` or `FTP_MOREDATA`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_nb_continue` example

</div>

```
<?php

// Initiate the download
$ret = ftp_nb_get($ftp, "test", "README", FTP_BINARY);
while ($ret == FTP_MOREDATA) {

   // Continue downloading...
   $ret = ftp_nb_continue($ftp);
}
if ($ret != FTP_FINISHED) {
   echo "There was an error downloading the file...";
   exit(1);
}
?>

    
```

</div>
