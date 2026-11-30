<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-nb-put.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_nb_put

Stores a file on the FTP server (non-blocking)

# Description

    int ftp_nb_put(FTP\Connection $ftp, string $remote_filename, string $local_filename, [int $mode = FTP_BINARY], [int $offset = 0])

`ftp_nb_put` stores a local file on the FTP server.

The difference between this function and the `ftp_put` is that this function uploads the file asynchronously, so your program can perform other operations while the file is being uploaded.

# Parameters

`ftp`  

`remote_filename`  
The remote file path.

`local_filename`  
The local file path.

`mode`  
The transfer mode. Must be either `FTP_ASCII` or `FTP_BINARY`.

`offset`  
The position in the remote file to start uploading to.

# Return Values

Returns `FTP_FAILED` or `FTP_FINISHED` or `FTP_MOREDATA`, or `false` on failure to open the local file.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 7.3.0 | The `mode` parameter is now optional. Formerly it has been mandatory. |

# Examples

<div class="example">

<div class="title">

`ftp_nb_put` example

</div>

```
<?php

// Initiate the Upload
$ret = ftp_nb_put($ftp, "test.remote", "test.local", FTP_BINARY);
while ($ret == FTP_MOREDATA) {
   
   // Do whatever you want
   echo ".";

   // Continue uploading...
   $ret = ftp_nb_continue($ftp);
}
if ($ret != FTP_FINISHED) {
   echo "There was an error uploading the file...";
   exit(1);
}
?>

    
```

</div>

<div class="example">

<div class="title">

Resuming an upload with `ftp_nb_put`

</div>

```
<?php

// Initiate
$ret = ftp_nb_put($ftp, "test.remote", "test.local", 
                      FTP_BINARY, ftp_size("test.remote"));
// OR: $ret = ftp_nb_put($ftp, "test.remote", "test.local", 
//                           FTP_BINARY, FTP_AUTORESUME);

while ($ret == FTP_MOREDATA) {
   
   // Do whatever you want
   echo ".";

   // Continue uploading...
   $ret = ftp_nb_continue($ftp);
}
if ($ret != FTP_FINISHED) {
   echo "There was an error uploading the file...";
   exit(1);
}
?>

    
```

</div>

# See Also

`ftp_nb_fput`, `ftp_nb_continue`, `ftp_put`, `ftp_fput`
