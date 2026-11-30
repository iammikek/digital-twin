<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-get-cert-locations.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_get_cert_locations

Retrieve the available certificate locations

# Description

    array openssl_get_cert_locations()

`openssl_get_cert_locations` returns an array with information about the available certificate locations that will be searched for SSL certificates.

# Parameters

# Return Values

Returns an array with the available certificate locations.

# Examples

<div class="example">

<div class="title">

`openssl_get_cert_locations` example

</div>

```
<?php
var_dump(openssl_get_cert_locations());
?>

    
```

    array(8) {
      ["default_cert_file"]=>
      string(21) "/usr/lib/ssl/cert.pem"
      ["default_cert_file_env"]=>
      string(13) "SSL_CERT_FILE"
      ["default_cert_dir"]=>
      string(18) "/usr/lib/ssl/certs"
      ["default_cert_dir_env"]=>
      string(12) "SSL_CERT_DIR"
      ["default_private_dir"]=>
      string(20) "/usr/lib/ssl/private"
      ["default_default_cert_area"]=>
      string(12) "/usr/lib/ssl"
      ["ini_cafile"]=>
      string(0) ""
      ["ini_capath"]=>
      string(0) ""
    }

        

</div>
