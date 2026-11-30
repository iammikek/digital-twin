<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-alloc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_alloc

Allocates space for a file to be uploaded

# Description

    bool ftp_alloc(FTP\Connection $ftp, int $size, [string $response = null])

Sends an `ALLO` command to the remote FTP server to allocate space for a file to be uploaded.

> [!NOTE]
> Many FTP servers do not support this command. These servers may return a failure code (`false`) indicating the command is not supported or a success code (`true`) to indicate that pre-allocation is not necessary and the client should continue as though the operation were successful. Because of this, it may be best to reserve this function for servers which explicitly require preallocation.

# Parameters

`ftp`  

`size`  
The number of bytes to allocate.

`response`  
A textual representation of the servers response will be returned by reference in `response` if a variable is provided.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_alloc` example

</div>

```
<?php

$file = "/home/user/myfile";

// connect to the server
$ftp = ftp_connect('ftp.example.com');
$login_result = ftp_login($ftp, 'anonymous', 'user@example.com');

if (ftp_alloc($ftp, filesize($file), $result)) {
  echo "Space successfully allocated on server.  Sending $file.\n";
  ftp_put($ftp, '/incoming/myfile', $file, FTP_BINARY);
} else {
  echo "Unable to allocate space on server.  Server said: $result\n";
}

ftp_close($ftp);

?>

    
```

</div>

# See Also

`ftp_put`, `ftp_fput`
