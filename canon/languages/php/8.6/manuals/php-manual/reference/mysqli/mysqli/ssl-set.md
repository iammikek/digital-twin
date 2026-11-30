<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/ssl-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::ssl_set

mysqli_ssl_set

Used for establishing secure connections using SSL

# Description

    true mysqli::ssl_set(string $key, string $certificate, string $ca_certificate, string $ca_path, string $cipher_algos)

    true mysqli_ssl_set(mysqli $mysql, string $key, string $certificate, string $ca_certificate, string $ca_path, string $cipher_algos)

Used for establishing secure connections using SSL. It must be called before `mysqli_real_connect`. This function does nothing unless OpenSSL support is enabled.

# Parameters

`key`  
The path name to the key file.

`certificate`  
The path name to the certificate file.

`ca_certificate`  
The path name to the certificate authority file.

`ca_path`  
The pathname to a directory that contains trusted SSL CA certificates in PEM format.

`cipher_algos`  
A list of allowable ciphers to use for SSL encryption.

# Return Values

If SSL setup is incorrect `mysqli_real_connect` will return an error when you attempt to connect.

# See Also

`mysqli_options`, `mysqli_real_connect`
