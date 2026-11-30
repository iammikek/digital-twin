<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-mdtm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_mdtm

Returns the last modified time of the given file

# Description

    int ftp_mdtm(FTP\Connection $ftp, string $filename)

`ftp_mdtm` gets the last modified time for a remote file.

> [!NOTE]
> Not all servers support this feature!

> [!NOTE]
> `ftp_mdtm` does not work with directories.

# Parameters

`ftp`  

`filename`  
The file from which to extract the last modification time.

# Return Values

Returns the last modified time as a *local* Unix timestamp on success, or -1 on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_mdtm` example

</div>

```
<?php

$file = 'somefile.txt';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

//  get the last modified time
$buff = ftp_mdtm($ftp, $file);

if ($buff != -1) {
    // somefile.txt was last modified on: March 26 2003 14:16:41.
    echo "$file was last modified on : " . date("F d Y H:i:s.", $buff);
} else {
    echo "Couldn't get mdtime";
}

// close the connection
ftp_close($ftp);

?>

    
```

</div>
