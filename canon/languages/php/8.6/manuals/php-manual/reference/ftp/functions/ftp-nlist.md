<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-nlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_nlist

Returns a list of files in the given directory

# Description

    array ftp_nlist(FTP\Connection $ftp, string $directory)

# Parameters

`ftp`  

`directory`  
The directory to be listed. This parameter can also include arguments, eg. `ftp_nlist($ftp, "-la /your/dir");`. Note that this parameter isn't escaped so there may be some issues with filenames containing spaces and other characters.

# Return Values

Returns an array of filenames from the specified directory on success or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_nlist` example

</div>

```
<?php

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// get contents of the current directory
$contents = ftp_nlist($ftp, ".");

// output $contents
var_dump($contents);

?>
  
    
```

    array(3) {
      [0]=>
      string(11) "public_html"
      [1]=>
      string(10) "public_ftp"
      [2]=>
      string(3) "www"

        

</div>

# See Also

`ftp_rawlist`, `ftp_mlsd`
