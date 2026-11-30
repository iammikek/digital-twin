<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-geterrorinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_geterrorinfo

Returns the error info

# Description

    array gnupg_geterrorinfo(resource $identifier)

# Parameters

`identifier`  

# Return Values

Returns an array with error info.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_geterrorinfo` example

</div>

```
<?php
$res = gnupg_init();
// this is called without any error
print_r(gnupg_geterrorinfo($res));
?>

    
```

    array(4) {
      ["generic_message"]=>
      bool(false)
      ["gpgme_code"]=>
      int(0)
      ["gpgme_source"]=>
      string(18) "Unspecified source"
      ["gpgme_message"]=>
      string(7) "Success"
    }

        

</div>

<div class="example">

<div class="title">

OO `gnupg_geterrorinfo` example

</div>

```
<?php
$gpg = new gnupg();
// error call
$gpg->decrypt('abc');
// error info should be displayed
print_r($gpg->geterrorinfo());
?>

    
```

    array(4) {
      ["generic_message"]=>
      string(14) "decrypt failed"
      ["gpgme_code"]=>
      int(117440570)
      ["gpgme_source"]=>
      string(5) "GPGME"
      ["gpgme_message"]=>
      string(7) "No data"
    }

        

</div>
